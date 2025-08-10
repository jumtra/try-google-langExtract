import textwrap

import langextract as lx


def extract_en() -> None:  # noqa: D103
    # 1. 抽出タスクの定義
    prompt = textwrap.dedent("""\
    Extract characters, emotions, and relationships in order of appearance.
    Use exact text for extractions. Do not paraphrase or overlap entities.
    Provide meaningful attributes for each entity to add context.""")

    # 2. few-shot の例を用意
    examples = [
        lx.data.ExampleData(
            text="LITTLE RED-CAP. I'll go visit my grandmother.",
            extractions=[
                lx.data.Extraction(
                    extraction_class="character",
                    extraction_text="LITTLE RED-CAP",
                    attributes={"role": "protagonist"},
                ),
                lx.data.Extraction(
                    extraction_class="emotion",
                    extraction_text="I'll go visit my grandmother.",
                    attributes={"feeling": "resolved"},
                ),
            ],
        ),
    ]

    # 3. 赤ずきんの抜粋テキスト（例）  # noqa: RUF003
    input_text = textwrap.dedent("""\
    Once upon a time there was a sweet little girl. Everyone who saw her liked her, but most of all her grandmother, who did not know what to give the child next. Once she gave her a little cap made of red velvet. Because it suited her so well, and she wanted to wear it all the time, she came to be known as Little Red Riding Hood. One day her mother said to her: "Come Little Red Riding Hood. Here is a piece of cake and a bottle of wine. Take them to your grandmother. She is sick and weak, and they will do her well. Mind your manners and give her my greetings. Behave yourself on the way, and do not leave the path, or you might fall down and break the glass, and then there will be nothing for your sick grandmother."
Little Red Riding Hood promised to obey her mother. The grandmother lived out in the woods, a half hour from the village. When Little Red Riding Hood entered the woods a wolf came up to her. She did not know what a wicked animal he was, and was not afraid of him. "Good day to you, Little Red Riding Hood." - "Thank you, wolf." - "Where are you going so early, Little Red Riding Hood?" - "To grandmother's." - "And what are you carrying under your apron?" - "Grandmother is sick and weak, and I am taking her some cake and wine. We baked yesterday, and they should give her strength." - "Little Red Riding Hood, just where does your grandmother live?" - "Her house is a good quarter hour from here in the woods, under the three large oak trees. There's a hedge of hazel bushes there. You must know the place," said Little Red Riding Hood. The wolf thought to himself: "Now there is a tasty bite for me. Just how are you going to catch her?" Then he said: "Listen, Little Red Riding Hood, haven't you seen the beautiful flowers that are blossoming in the woods? Why don't you go and take a look? And I don't believe you can hear how beautifully the birds are singing. You are walking along as though you were on your way to school in the village. It is very beautiful in the woods.""")  # noqa: E501

    # 4. 抽出の実行
    result = lx.extract(
        text_or_documents=input_text,
        prompt_description=prompt,
        examples=examples,
        model_id="gemini-2.5-flash",  # 適宜調整可
        extraction_passes=2,
        max_workers=4,
        max_char_buffer=1000,
    )

    # 5. 抽出結果の保存
    lx.io.save_annotated_documents([result], output_name="en_extraction.jsonl")

    # 6. HTML 化して可視化
    html_content = lx.visualize("test_output/en_extraction.jsonl")
    with open("en_visualization.html", "w", encoding="utf-8") as f:  # noqa: PTH123
        f.write(html_content)
