def validate_mcqs(result, requested_count):

    errors = []

    questions = result.questions

    # --------------------------------
    # Check question count
    # --------------------------------

    if len(questions) != requested_count:

        errors.append(
            f"Expected {requested_count} questions, "
            f"but received {len(questions)}."
        )

    # --------------------------------
    # Check duplicate questions
    # --------------------------------

    seen_questions = set()

    for index, mcq in enumerate(
        questions,
        start=1
    ):

        question = mcq.question.strip().casefold()

        if not question:

            errors.append(
                f"Question {index} is empty."
            )

        if question in seen_questions:

            errors.append(
                f"Question {index} is a duplicate."
            )

        seen_questions.add(question)

        # --------------------------------
        # Check options
        # --------------------------------

        options = [
            mcq.option_a,
            mcq.option_b,
            mcq.option_c,
            mcq.option_d
        ]

        if any(
            not option.strip()
            for option in options
        ):

            errors.append(
                f"Question {index} has an empty option."
            )

        # --------------------------------
        # Check answer
        # --------------------------------

        if mcq.answer not in {
            "A",
            "B",
            "C",
            "D"
        }:

            errors.append(
                f"Question {index} has an invalid answer."
            )

        # --------------------------------
        # Check explanation
        # --------------------------------

        if not mcq.explanation.strip():

            errors.append(
                f"Question {index} has no explanation."
            )

    return errors