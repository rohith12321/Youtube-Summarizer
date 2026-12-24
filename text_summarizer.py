from transformers import pipeline
import math

model_path = "./Models/distilbart"

text_summary = pipeline(
    "summarization",
    model=model_path,
    device=-1
)

tokenizer = text_summary.tokenizer

def get_chunks(text):
    tokens = tokenizer.encode(
        text,
        add_special_tokens=False,
        truncation=False,
        verbose=False
    )

    n = len(tokens)
    chunks = []

    print(f"Total tokens: {n}")

    i = 0

    while i < n:
        remaining = n - i
        num_chunks = math.ceil(remaining / 900)
        chunk_size = math.ceil(remaining / num_chunks)

        j = i + chunk_size

        if j < n:
            for k in range(j, max(i, j - 100), -1):
                word = tokenizer.decode([tokens[k - 1]])

                if word.strip().endswith((".", "?", "!")):
                    j = k
                    break

        chunk = tokenizer.decode(tokens[i:j])
        chunks.append(chunk)

        print(f"Chunk {len(chunks)}: [{i}, {j}) | Size: {j - i}")

        i = j

    print(f"Total chunks: {len(chunks)}")

    return chunks


def summarize(text):
    tokens = tokenizer.encode(text, add_special_tokens=False)

    length = len(tokens)

    max_len = max(10, min(200, length // 4))
    min_len = max(2, min(60, length // 10))

    print(f"Input tokens: {length}")
    print(f"Min length: {min_len}")
    print(f"Max length: {max_len}")

    result = text_summary(
        text,
        max_length=max_len,
        min_length=min_len,
        do_sample=False
    )

    summary = result[0]["summary_text"].strip()

    output_tokens = tokenizer.encode(summary, add_special_tokens=False)

    print(f"Output tokens: {len(output_tokens)}")
    print(f"Compression ratio: {100 * len(output_tokens) / length:.2f}%")

    return summary


def summarize_video(text, detailed=False, depth=0):
    print("\n" + "=" * 70)
    print(f"RECURSION DEPTH: {depth}")
    print(f"DETAILED MODE: {detailed}")
    print("=" * 70)

    chunks = get_chunks(text)

    if len(chunks) == 0:
        return ""

    summaries = []

    for i, chunk in enumerate(chunks):
        print("\n" + "-" * 70)
        print(f"PROCESSING CHUNK {i + 1}/{len(chunks)}")
        print("-" * 70)

        print("\nOriginal chunk:")
        print(chunk)

        print("\nGeneration details:")

        summary = summarize(chunk)

        print("\nGenerated summary:")
        print(summary)

        summaries.append(summary)

    combined = "\n\n".join(summaries)

    combined_tokens = tokenizer.encode(
        combined,
        add_special_tokens=False,
        verbose=False
    )

    print("\n" + "=" * 70)
    print(f"Combined summary tokens: {len(combined_tokens)}")
    print(f"Number of summaries: {len(summaries)}")
    print("=" * 70)

    if detailed:
        print("Returning detailed summary")
        return combined

    if len(chunks) == 1:
        print("Base case reached")
        return combined

    print("Recursively summarizing combined summaries")

    return summarize_video(combined, detailed=detailed, depth=depth + 1)


if __name__ == "__main__":
    text = input("Enter text: ")
    print(summarize_video(text, detailed=True))