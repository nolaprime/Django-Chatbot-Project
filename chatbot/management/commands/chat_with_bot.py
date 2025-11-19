"""
Django management command that lets you chat with a ChatterBot bot
directly from the terminal.

Usage:
    python manage.py chat_with_bot
"""

from django.core.management.base import BaseCommand
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer


class Command(BaseCommand):
    """
    Django command class. Django will call the handle() method
    when you run `python manage.py chat_with_bot`.
    """
    help = "Start a simple terminal chat session with a ChatterBot bot."

    def handle(self, *args, **options):
        # Inform the user that the bot is starting
        self.stdout.write(self.style.NOTICE("Initializing chat bot..."))

        # Create (or connect to) the bot instance.
        chatbot = ChatBot(
            "TerminalBot",
            storage_adapter="chatterbot.storage.SQLStorageAdapter",
            database_uri="sqlite:///db.sqlite3",  # use your existing SQLite DB
            logic_adapters=[
                {
                    "import_path": "chatterbot.logic.BestMatch",
                    "default_response": "I am not sure I understand. Can you rephrase?",
                    "maximum_similarity_threshold": 0.65,
                }
            ],
        )

        # Train the bot with the English corpus
        self.stdout.write(self.style.NOTICE("Training bot on English corpus (this may take a moment)..."))
        trainer = ChatterBotCorpusTrainer(chatbot)
        trainer.train("chatterbot.corpus.english")

        self.stdout.write(self.style.SUCCESS("\nBot is ready!"))
        self.stdout.write("Type your message and press Enter. "
                          "Type 'quit', 'exit', or press Ctrl+C to leave.\n")

        # Main chat loop
        while True:
            try:
                user_input = input("user: ").strip()
            except (KeyboardInterrupt, EOFError):
                self.stdout.write(self.style.WARNING("\nExiting chat. Goodbye!"))
                break

            if not user_input:
                continue

            if user_input.lower() in ("quit", "exit", "bye"):
                self.stdout.write("bot: Goodbye! Have a great day.")
                break

            # Get a response from the bot
            bot_response = chatbot.get_response(user_input)

            # Print the bot response
            self.stdout.write(f"bot: {bot_response}")

