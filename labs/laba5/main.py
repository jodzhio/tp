from abc import ABC, abstractmethod

class ReportStore:
    def __init__(self):
        self.reads = 0
        self.reports = {"R1": "Лабораторные", "R2": "Курсовая работа"}

    def read(self, report_id: str) -> str:
        self.reads += 1
        return self.reports[report_id]

class CachedReportStore:
    def __init__(self, source: ReportStore):
        self.source = source
        self.cache: dict[str, str] = {}

    def read(self, report_id: str) -> str:
        if report_id not in self.cache:
            self.cache[report_id] = self.source.read(report_id)
        return self.cache[report_id]

class Output(ABC):
    @abstractmethod
    def write(self, text: str) -> None:
        pass

class ConsoleOutput(Output):
    def write(self, text: str) -> None:
        print(text)

class BufferOutput(Output):
    def __init__(self):
        self.messages: list[str] = []

    def write(self, text: str) -> None:
        self.messages.append(text)

class ReportView(ABC):
    def __init__(self, output: Output):
        self.output = output

    def show(self, title: str, submitted: int) -> None:
        self.output.write(self.format(title, submitted))

    @abstractmethod
    def format(self, title: str, submitted: int) -> str:
        pass

class Summary(ReportView):
    def format(self, title: str, submitted: int) -> str:
        return f"{title}: {submitted} работ"

class Detailed(ReportView):
    def format(self, title: str, submitted: int) -> str:
        return f"Отчёт «{title}». Сдано работ: {submitted}"

class Sender(ABC):
    @abstractmethod
    def send(self, text: str) -> None:
        pass

class ExternalPublisher:
    def __init__(self):
        self.payloads: list[dict[str, str]] = []

    def publish(self, body: dict[str, str]) -> None:
        self.payloads.append(body)

class PublisherAdapter(Sender):
    def __init__(self, publisher: ExternalPublisher):
        self.publisher = publisher

    def send(self, text: str) -> None:
        self.publisher.publish({"message": text})

def notify(sender: Sender, text: str) -> None:
    sender.send(text)

store = ReportStore()
cached = CachedReportStore(store)
assert cached.read("R1") == "Лабораторные"
assert cached.read("R1") == "Лабораторные"
assert store.reads == 1
assert cached.read("R2") == "Курсовая работа"
assert cached.read("R2") == "Курсовая работа"
assert store.reads == 2

console = ConsoleOutput()
buffer = BufferOutput()
for view in (Summary, Detailed):
    view(console).show("Лабораторные", 18)
    view(buffer).show("Лабораторные", 18)
assert buffer.messages == [
    "Лабораторные: 18 работ",
    "Отчёт «Лабораторные». Сдано работ: 18",
]

summary = Summary(console)
summary.output = buffer
summary.show("Курсовые", 5)
assert buffer.messages[-1] == "Курсовые: 5 работ"

publisher = ExternalPublisher()
adapter = PublisherAdapter(publisher)
notify(adapter, "Отчёт готов")
notify(adapter, "Работа принята")
assert publisher.payloads == [
    {"message": "Отчёт готов"},
    {"message": "Работа принята"},
]
