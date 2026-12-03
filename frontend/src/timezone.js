export function getClientTimezone() {
  return Intl.DateTimeFormat().resolvedOptions().timeZone || 'UTC'
}

export function formatDateForUser(isoDate, timeZone, locale = 'en-US') {
  const date = new Date(isoDate)
  if (Number.isNaN(date.getTime())) return 'Invalid date'
  return new Intl.DateTimeFormat(locale, { timeZone, dateStyle: 'medium', timeStyle: 'short' }).format(date)
}

export function getGreetingFromTimeZone(timeZone) {
  const hour = Number(new Intl.DateTimeFormat('en-US', { hour: 'numeric', hour12: false, timeZone }).format(new Date()))
  if (hour < 12) return 'Good morning'
  if (hour < 18) return 'Good afternoon'
  return 'Good evening'
}

export function getGreetingForUser(userTimezone) {
  return getGreetingFromTimeZone(userTimezone || getClientTimezone())
}

export function getCurrentTimeForUser(userTimezone, locale = 'en-US') {
  return new Intl.DateTimeFormat(locale, {
    timeZone: userTimezone || getClientTimezone(),
    hour: 'numeric',
    minute: '2-digit',
    second: '2-digit',
    hour12: true,
  }).format(new Date())
}
