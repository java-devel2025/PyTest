from django.core.management.base import BaseCommand
from search.opensearch_client import create_index, load_documents

class Command(BaseCommand):
    help = "Создать индекс и загрузить документы в OpenSearch"

    def handle(self, *args, **kwargs):
        create_index()
        load_documents()
        self.stdout.write(self.style.SUCCESS("Индекс создан и документы загружены"))
