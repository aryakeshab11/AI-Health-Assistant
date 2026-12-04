# Privacy Notice

This project uses third-party providers (OpenAI, Stripe, Kaggle) and may process data to provide retrieval and language-model-based responses. The following is a concise summary:

- Data collected: user account information (email, password hash), optional user-provided data, generated embeddings and indices derived from public datasets (NHANES), and minimal payment metadata (provider id, amount, currency) for license tracking.
- Payment handling: We use Stripe Checkout — no raw card data is stored on our servers. Only provider identifiers and transaction metadata are kept.
- Retention: Embeddings and index files are stored until manually removed or rotated. If you request deletion, raise an issue and we will remove your data and delete related indices.
- Third parties: OpenAI is used for embeddings and completions. Kaggle hosts the dataset — we do not upload private data back to Kaggle.
- Contact: For privacy or data deletion requests, open an issue labeled `privacy` or email the project owner.
