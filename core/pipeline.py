from core.chunking import split_text


class SummarizationPipeline:

    def __init__(self, summarizer, chunk_size: int):
        self.summarizer = summarizer
        self.chunk_size = chunk_size

    def summarize_document(self, text: str):
        chunks = split_text(text, self.chunk_size)

        partial_summaries = [
            self.summarizer.summarize(chunk)
            for chunk in chunks
        ]

        combined = "\n".join(partial_summaries)

        if len(partial_summaries) > 1:
            return self.summarizer.summarize(combined)

        return combined

    def summarize_corpus(self, documents: dict):
        file_summaries = {}

        for filename, text in documents.items():
            print(f"Summarizing file: {filename}")
            file_summaries[filename] = self.summarize_document(text)

        combined = "\n".join(file_summaries.values())
        final_summary = self.summarizer.summarize(combined)

        return file_summaries, final_summary
