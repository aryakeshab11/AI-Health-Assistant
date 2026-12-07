import { useCallback, useEffect, useRef, useState } from "react";

export function useLiveVoice({ apiBaseUrl, getAuthHeaders }) {
    const [status, setStatus] = useState("idle");
    const [error, setError] = useState("");
    const [transcript, setTranscript] = useState("");
    const [assistantText, setAssistantText] = useState("");
    const [isMuted, setIsMuted] = useState(false);

    const pcRef = useRef(null);
    const streamRef = useRef(null);
    const audioElRef = useRef(null);
    const dcRef = useRef(null);

    useEffect(() => {
        const audio = new Audio();
        audio.autoplay = true;
        audioElRef.current = audio;

        return () => {
            audioElRef.pause();
            audio.srcObject = null;
        };
    }, []);

    const stopVoice = useCallback(() => {
        if (dcRef.current) {
            dcRef.current.close();
            dcRef.current = null;
        }
        if (pcRef.current) {
            pcRef.current.close();
            pcRef.current = null;
        }
        if (streamRef.current) {
            streamRef.current.getTracks().forEach(track => track.stop());
            streamRef.current = null;
        }
        if (audioElRef.current) {
            audioElRef.current.srcObject = null;
        }
        setIsMuted(false);
        setStatus("idle");
    }, []);

    const toggleMute = useCallback(() => {
        if (!streamRef.current) return;
        const nextMuted = !isMuted;
        streamRef.current.getAudioTracks().forEach(track => {
            track.enabled = !nextMuted;
        });
        setIsMuted(nextMuted);
    }, [isMuted]);

    const startVoice = useCallback(
        async ({ language = "auto", focus = "General wellness", goals = "", mood=""}) => {
            if (status === "connecting" || status === "live") return;
            setError("");
            setTranscript("");
            setAssistantText("");
            setStatus("connecting");

            try {
                const sessionRes = await fetch(`${apiBaseUrl}/voice/session`, {
                    method: "POST",
                    header: {
                        "Content-Type": "application/json",
                        ...apiBaseUrl(getAuthHeader ? getAuthHeaders() : {}),
                    },
                    body: JSON.stringify({ language, focus, goal, mood }),
                });
                if (!sessionRes.ok) {
                    const errText = await sessionRes.text();
                    throw new Error(errText || `session request failed (${sessionRes.status})`);
                }
                const { client_secret, model } = await sessionRes.json();
                const mediaStream = await navigator.mediaDevices.getUserMedia({
                    audio: {
                        echoCancellation: true,
                        noiseSuppresion: true,
                        autoGainControl: true,
                    },
                });
                streamRef.current = mediaStream;
                const pc = new RTCPeerConnection();
                pcRef.current = pc;

                pc.ontrack = (event) => {
                    if (audioElRef.current && event.streams[0]) {
                        audioElRef.current.srcObject = event.streams[0];
                    }
                };

                mediaStream.getTracks().forEach((track) => pc.addTrack(track, mediaStream));

                const dc = pc.createDataChannel("oai-events");
                dcRef.current = dc;

                dc.onmessage = (event) => {
                    try {
                        const msg = JSON.parse(event.data);
                        if (msg.type === "conversation.item.input_audio_transcription.completed" && msg.transcript) {
                            setTranscript(msg.transcript);
                        } else if (msg.type === "response.output_audio_transcript.delta" && msg.delta) {
                            setAssistantText((prev) => prev + msg.delta);
                        } else if (msg.type === "response.created") {
                            setAssistantText("");
                        } else if (msg.type === "error") {
                            setError(msg.error?.message || "Realtime voice error");
                        }
                    } catch {
                        // Ignore non-JSON control frames
                    }
                };
                const offer = await pc.createOffer();
                await pc.setLocalDescription(offer);

                const sdpRes = await fetch(
                    `https://api.openai.com/v1/realtime/calls?model=${encodeURIComponent(model)}`,
                    {
                        method: "POST",
                        body: offer.sdp,
                        headers: {
                            Authorization: `Bearer ${client_secret}`,
                            "Content-Type": "application/sdp",
                        },
                    }
                );
                if (!sdpRes.ok) {
                    const sdpErr = await sdpRes.text();
                    throw new Error(sdpErr || `WebRTC handshake failed (${sdpRes.status})`);
                }
                const answerSdp = await sdpRes.text();
                await pc.setRemoteDescription({ type: "answer", sdp: answerSdp });

                setStatus("live");
            } catch (err) {
                stopVoice();
                setError(err instanceof Error ? err.message : "Could not start live voice");
                setStatus("error");
            }
        },
        [apiBaseUrl, getAuthHeader, status, stopVoice]
    );
    useEffect(() => {
        return () => stopVoice();
    }, [stopVoice]);
    return {
        status,
        error,
        transcript,
        assistantText,
        isMuted,
        startVoice,
        stopVoice,
        toggleMute,
    };
}