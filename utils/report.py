import os

from err import MessageEmpty


def report(message: str) -> None:
    if not message or not message.split():
        raise MessageEmpty(message="A mensagem não pode estar vazia.", erros=["404"])

    current_file: str = os.path.abspath(__file__).split("/")[-1].split(".")[0]

    report_path: str = f"reports/{current_file}.txt"
    with open(report_path, "w") as p:
        p.write(message)
