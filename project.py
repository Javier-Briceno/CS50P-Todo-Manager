import re
import sys
from datetime import date
import os

STATUS_PATTERN = re.compile(r"^-\s\[(?P<mark>[ xX])\]\s+(?P<rest>.*)$")
DUE_PATTERN = re.compile(r"\s+!(?P<due>\d{4}-\d{2}-\d{2})\s*$")
TAG_PATTERN = re.compile(r"\s+#(?P<tag>[\w\-]+)\s*$")
CONTEXT_PATTERN = re.compile(r"\s+@(?P<context>[\w\-]+)\s*$")

PATH_FILE = "todo.md"

# TOKEN_ORDER = ["status", "text", "context", "tag", "due"]

class Task():
    def __init__(
        self,
        done: bool = False,
        title: str = "",
        context: str | None = None,
        tags: list | None = None,
        due: str | None = None
    ):
        self.done = done
        self.title = title
        self.context = context
        self.tags = [] if tags is None else tags
        self.due = due
    
    """
    Parses a line of text to create a Task object
    Task is quoted so Python treats it as a forward reference
    """
    # class method is used to allow for the class to be referenced before it is fully defined
    @classmethod
    def from_line(cls, line: str) -> "Task":
        data = parse_task_line(line)
        # Take the parsed dict, unpack its keys/values as arguments, and return a new instance of the current class.
        return cls(**data)
    
    def to_line(self) -> str:
        return format_task_dict(self.to_dict())
    
    def is_due_on_or_before(self, target_date: date) -> bool:
        # if it has not due date, then not "due" at all
        if self.due is None:
            return False
        # due date to date format
        due_date: date = date.fromisoformat(self.due)
        # compare dates
        return due_date <= target_date
    
    def to_dict(self) -> dict:
        return {
            "done": self.done,
            "title": self.title,
            "context": self.context,
            "tags": self.tags,
            "due": self.due
        }
        
# PURE FUNCTIONS
# parsing helper        
def parse_task_line(line: str) -> dict:
    """
    Parses a line of text to extract task attributes.
    Returns a dictionary with keys 'done', 'title', 'context', 'tags', and 'due'.
    """
    # delete whitespaces on the start and end
    s: str = line.strip()
    # parse task status
    m = STATUS_PATTERN.match(s)
    if not m:
        raise ValueError("Invalid format: Status indicator missing or malformed")
    mark: str = m.group("mark")
    rest: str = m.group("rest").strip()
    done: bool = (mark.lower() == 'x')
    
    # initialize in case they are not present in the task
    due: str = None; tags: list = []; context: str = None
    
    while True:
        # parse due status
        if m := DUE_PATTERN.search(rest):
            if due is None:
                due = m.group("due")
                # cuts the string until where the match started and right strip after
                rest = rest[:m.start()].rstrip()
                continue
            else:
                raise ValueError("Only 1 due date per task is allowed")
        # parse tag status
        if m := TAG_PATTERN.search(rest):
            tag: str = m.group("tag").lower()
            if tag not in tags:
                tags.append(tag)
            rest = rest[:m.start()].rstrip()
            continue
        # parse context status
        if m := CONTEXT_PATTERN.search(rest):
            if context is None:
                context = m.group("context").lower()
                rest = rest[:m.start()].rstrip()
                continue
            else:
                raise ValueError("Each task can only have one context")
        # if nothing has been parsed in this iteration exit the loop (title remaining)
        break
    title: str = rest.strip()
    # validate task title
    if title == "":
        raise ValueError("Empty Title is not allowed")
    # validate due date
    if due is not None:
        try:
            date.fromisoformat(due)
        except ValueError:
            raise ValueError("Invalid date format, expected YYYY-MM-DD")
        
    return {"done": done, "title": title, "context": context, "tags": tags, "due": due}

# formatting helper
def format_task_dict(task_dict: dict) -> str:
    # basic task structure: status + title
    parts: list = ['- [x]' if task_dict['done'] else '- [ ]', task_dict['title']]
    if task_dict['context']: parts.append(f"@{task_dict['context']}")
    if task_dict['tags']:
        for tag in task_dict['tags']:
            parts.append(f"#{tag}")
    if task_dict['due']: parts.append(f"!{task_dict['due']}")
    # join every element with whitespace and return
    return " ".join(parts)

def is_valid_token(s):
    s = s.strip().lower()
    # FULL MATCH
    return re.fullmatch(r"^[\w\-]+$", s) is not None

def unique_preserving_order(seq):
    seen = set()
    result = []
    for item in seq:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

def print_usage_and_exit(code=2, msg=None):
    if msg:
        print(f"Error: {msg}")
    print("usage:")
    print("  python todo.py add <title words...> [@context] [#tag ...] [!YYYY-MM-DD]")
    print("  python todo.py list")
    print("  python todo.py done <index>")
    print("  python todo.py agenda [YYYY-MM-DD]")
    sys.exit(code)

# FILE I/O SECTION
def read_all_tasks(path: str) -> list[Task]:
    # checks first if files exists
    if not os.path.exists(path):
        #raise FileNotFoundError(f"{path} not found")
        return []
    
    tasks = []
    
    # encoding handles non‑ASCII reliably
    # mode='r' is default
    with open(path, encoding="utf-8") as file:
        # adding index for debugging purposes
        for index, line in enumerate(file, start=1):
            # strip every line so we can skip the empty ones
            stripped = line.strip()
            if not stripped:
                continue
            try:
                task = Task.from_line(stripped)
                tasks.append(task)
            except ValueError as e:
                raise ValueError(f"{path}:{index}: invalid task line: {stripped}") from e
    return tasks
    
def append_task(path: str, task: Task) -> None:
    # mode append, if not found will be created
    with open(path, mode='a', encoding='utf-8') as file:
        file.write(task.to_line() + "\n")
    
def write_tasks(path: str, tasks: list[Task]) -> None:
    # this opens the file in write mode, creates it if doesn't exist
    # overwrites existing file
    with open(path, mode="w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task.to_line() + "\n")

# OPERATIONS
def add_task(path: str, title: str, context: str = None, tags: list = None, due: str = None) -> Task:
    # validation steps
    if not title or title.strip() == "":
        raise ValueError("Title is empty")
    # normalizing title
    title = " ".join(title.split())
    if context:
        if not is_valid_token(context):
            raise ValueError("Context must be [A-Za-z0-9_-] only")
        # normalize context
        context = context.strip().lower()
    tags = [] if tags is None else tags
    normalized = []
    for index, tag in enumerate(tags, start=1):
        if not is_valid_token(tag):
            raise ValueError(f"Tag {index} must be [A-Za-z0-9_-] only")
        # normalizing tags
        normalized.append(tag.strip().lower())
    tags = unique_preserving_order(normalized)
    
    if due:
        try:
            date.fromisoformat(due)
        except ValueError as e:
            raise ValueError("Invalid date") from e
    
    task = Task(done=False, title=title, context=context, tags=tags, due=due)
    append_task(path, task)
    return task

def list_tasks(path: str) -> list[tuple[int, Task]]:
    tasks = read_all_tasks(path)
    return [(i, task) for i, task in enumerate(tasks)]

def complete_task(path: str, index: int) -> Task:
    tasks = read_all_tasks(path)
    if index < 0 or index >= len(tasks):
        raise IndexError(f"Index {index} out of range (0..{len(tasks)-1})")
    t = tasks[index]
    t.done = True
    write_tasks(path, tasks)
    return t

def agenda(path: str, target_date: date) -> list[Task]:
    tasks = read_all_tasks(path)
    filtered_tasks = []
    for task in tasks:
        if not task.done and task.due is not None and task.is_due_on_or_before(target_date):
            filtered_tasks.append(task)
    filtered_tasks.sort(key=lambda t: date.fromisoformat(t.due))
    return filtered_tasks
    
def main():
    argv = sys.argv[1:]
    if not argv:
        print_usage_and_exit(2)
    
    cmd = argv[0]
    
    if cmd == "add":
        # expect: add "<text>" [@context] [#tag ...] [!YYYY-MM-DD]
        # parse argv[1:] to extract: title, context, tags[], due
        #   - title is the first arg (quoted) or until a token starts with @/#/!
        #   - tokens:
        #       startswith("@") -> context (at most one)
        #       startswith("#") -> tags.append(token[1:])
        #       startswith("!") -> due = token[1:]
        args = argv[1:]
        title_parts = []
        context = None
        tags = []
        due = None
        
        for token in args:
            if token.startswith("@"):
                # check if nothing has been assigned to context yet
                if context is not None:
                    raise ValueError("Only one @context allowed")
                if token == "@": print_usage_and_exit(2, "Context cannot be empty")
                context = token[1:] # strip the '@'
            elif token.startswith("#"):
                if token == "#": print_usage_and_exit(2, "Tag cannot be empty")
                tags.append(token[1:]) # strip the '#'
            elif token.startswith("!"):
                # check if nothing has been assigned to due yet
                if due is not None:
                    raise ValueError("Only one !due allowed")
                if token == "!": print_usage_and_exit(2, "Due date cannot be empty")
                due = token[1:] # strip the '!'
            else:
                # part of the title
                title_parts.append(token)
        
        title = " ".join(title_parts)
        if not title:
            print_usage_and_exit(2, "Title required")
        t = add_task(PATH_FILE, title, context, tags, due)
        print("Task added: ", t.to_line())
        sys.exit(0)
        
    elif cmd == "list":
        items = list_tasks(PATH_FILE)
        if not items:
            print("(empty)")
            sys.exit(0)
        for i, task in items:
            print(f"{i}: {task.to_line()}")
        sys.exit(0)
    
    elif cmd == "done":
        if len(argv) < 2:
            print_usage_and_exit(2, "done requires an index")
        try:
            index = int(argv[1])
        except ValueError:
            print_usage_and_exit(2, "Index must be an integer")
        t = complete_task(PATH_FILE, index)
        print(f"Marked as done: {t.to_line()}")
        sys.exit(0)
    
    elif cmd == "agenda":
        target = argv[1] if len(argv) > 1 else date.today().isoformat()
        try:
            target_date = date.fromisoformat(target)
        except ValueError:
            print_usage_and_exit(2, "Invalid date. Use YYYY-MM-DD")
        tasks = agenda(PATH_FILE, target_date)
        print(f"Agenda for {target}:")
        if not tasks:
            print("(none)")
        else:
            for t in tasks:
                print(t.to_line())
        sys.exit(0)
        
    else:
        print_usage_and_exit(2)
    
if __name__ == "__main__":
    main()
        
        
    