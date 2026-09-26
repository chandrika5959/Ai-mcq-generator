from mcq_generator import generate_mcqs


study_material = """
Java is an object-oriented programming language.

Inheritance allows one class to acquire properties
and methods from another class.

The extends keyword is used for class inheritance.

Method overloading occurs when methods have the same
name but different parameter lists.

Method overriding occurs when a subclass provides its
own implementation of a method defined in the parent class.

Encapsulation means wrapping data and methods into a
single unit and restricting direct access to internal data.
"""


result = generate_mcqs(
    text=study_material,
    number=3,
    subject="Java",
    difficulty="Medium"
)


for index, mcq in enumerate(
    result.questions,
    start=1
):

    print()
    print("=" * 60)

    print(f"Question {index}:")
    print(mcq.question)

    print(f"A. {mcq.option_a}")
    print(f"B. {mcq.option_b}")
    print(f"C. {mcq.option_c}")
    print(f"D. {mcq.option_d}")

    print()
    print(f"Answer: {mcq.answer}")

    print(
        f"Explanation: {mcq.explanation}"
    )