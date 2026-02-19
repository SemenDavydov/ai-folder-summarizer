import os
from config import settings
from extractors.factory import get_extractor
from llm.openrouter import OpenRouterSummarizer
from core.pipeline import SummarizationPipeline


def load_documents(folder: str):
    documents = {}

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        extractor = get_extractor(path)
        if not extractor:
            continue

        print(f"Extracting: {filename}")
        documents[filename] = extractor.extract(path)

    return documents


def save_results(file_summaries, final_summary):
    with open(settings.output_file, "w", encoding="utf-8") as f:
        f.write("=== FILE SUMMARIES ===\n\n")

        for name, summary in file_summaries.items():
            f.write(f"\n--- {name} ---\n")
            f.write(summary + "\n")

        f.write("\n\n=== FINAL SUMMARY ===\n")
        f.write(final_summary)


def main():
    documents = load_documents(settings.input_folder)

    summarizer = OpenRouterSummarizer(
        settings.openrouter_api_key,
        settings.model_name
    )

    pipeline = SummarizationPipeline(
        summarizer,
        settings.chunk_size
    )

    file_summaries, final_summary = pipeline.summarize_corpus(documents)

    save_results(file_summaries, final_summary)

    print("\nFinal summary:")
    print(final_summary)


if __name__ == "__main__":
    main()
