"""Quiz bot: ask the practice API five questions and print the answers.

Run it from the top folder of the repository:
    python session-04/round_4/quiz_bot.py
"""
import logging
import time

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

from practice_api import ask

QUESTIONS = [
    "What is a token?",
    "What is a context window?",
    "What does temperature change?",
    "What is a system prompt?",
    "What is a stack trace?",
]

for question in QUESTIONS:
    print(f"\nQ: {question}")
    try:
        answer = ask(question)
        print(f"A: {answer}")
    # except Exception:
    #     print("Something went wrong.")
    
    # except Exception as exc:
    #     print(f"Something went wrong ({type(exc).__name__}): {exc}")

    # except Exception:
    #     traceback.print_exc()
    #     print("Something went wrong.")

    except Exception as error:
        logging.error("ask failed: question=%r error=%s", question, error)

    time.sleep(2.5)