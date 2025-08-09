import tkinter as tk
class Node:
    def __init__(self, word, frequency=1, color="R"):
        self.word = word
        self.frequency = frequency
        self.color = color  # 'R' for Red, 'B' for Black
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    def __init__(self):
        self.NULL = Node(None, 0, "B")  # Null node to represent leaves
        self.root = self.NULL

    def insert(self, word):
        node = self.root
        parent = None

        while node != self.NULL:
            parent = node
            if word == node.word:
                node.frequency += 1  # Increase frequency if word exists
                return
            elif word < node.word:
                node = node.left
            else:
                node = node.right

        new_node = Node(word)
        new_node.left = self.NULL
        new_node.right = self.NULL
        new_node.parent = parent

        if parent is None:
            self.root = new_node  # New root
        elif word < parent.word:
            parent.left = new_node
        else:
            parent.right = new_node

        new_node.color = "R"
        self.fix_insert(new_node)

    def fix_insert(self, node):
        while node != self.root and node.parent.color == "R":
            if node.parent == node.parent.parent.left:
                uncle = node.parent.parent.right
                if uncle.color == "R":
                    node.parent.color = "B"
                    uncle.color = "B"
                    node.parent.parent.color = "R"
                    node = node.parent.parent
                else:
                    if node == node.parent.right:
                        node = node.parent
                        self.rotate_left(node)
                    node.parent.color = "B"
                    node.parent.parent.color = "R"
                    self.rotate_right(node.parent.parent)
            else:
                uncle = node.parent.parent.left
                if uncle.color == "R":
                    node.parent.color = "B"
                    uncle.color = "B"
                    node.parent.parent.color = "R"
                    node = node.parent.parent
                else:
                    if node == node.parent.left:
                        node = node.parent
                        self.rotate_right(node)
                    node.parent.color = "B"
                    node.parent.parent.color = "R"
                    self.rotate_left(node.parent.parent)

        self.root.color = "B"

    def rotate_left(self, node):
        right_child = node.right
        node.right = right_child.left
        if right_child.left != self.NULL:
            right_child.left.parent = node

        right_child.parent = node.parent
        if node.parent is None:
            self.root = right_child
        elif node == node.parent.left:
            node.parent.left = right_child
        else:
            node.parent.right = right_child

        right_child.left = node
        node.parent = right_child

    def rotate_right(self, node):
        left_child = node.left
        node.left = left_child.right
        if left_child.right != self.NULL:
            left_child.right.parent = node

        left_child.parent = node.parent
        if node.parent is None:
            self.root = left_child
        elif node == node.parent.right:
            node.parent.right = left_child
        else:
            node.parent.left = left_child

        left_child.right = node
        node.parent = left_child

    def search_prefix(self, node, prefix, results):
        if node == self.NULL:
            return

        if node.word.startswith(prefix):
            results.append((node.word, node.frequency))

        if prefix < node.word:
            self.search_prefix(node.left, prefix, results)

        self.search_prefix(node.right, prefix, results)

    def autocomplete(self, prefix):
        results = []
        self.search_prefix(self.root, prefix, results)
        results.sort(key=lambda x: -x[1])  # Sort by frequency (descending)
        return [word for word, _ in results]


# GUI using Tkinter
class AutocompleteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Autocomplete using Red-Black Tree")
        self.root.geometry("400x400")

        self.tree = RedBlackTree()
        self.add_sample_words()

        self.label = tk.Label(root, text="Type a word:", font=("Poppins", 12))
        self.label.pack(pady=5)

        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=5)
        self.entry.bind("<KeyRelease>", self.on_type)

        self.listbox = tk.Listbox(root, font=("Arial", 12), height=10)
        self.listbox.pack(pady=5)

        self.add_word_btn = tk.Button(root, text="Add Word", command=self.add_word)
        self.add_word_btn.pack(pady=5)

    def add_sample_words(self):
        words = ["apple"]
        for word in words:
            self.tree.insert(word)

    def on_type(self, event):
        """Triggered when the user types in the entry box."""
        prefix = self.entry.get()
        if prefix:
            suggestions = self.tree.autocomplete(prefix)
            self.listbox.delete(0, tk.END)
            for word in suggestions:
                self.listbox.insert(tk.END, word)
        else:
            self.listbox.delete(0, tk.END)

    def add_word(self):
        """Add a new word to the Red-Black Tree."""
        new_word = self.entry.get().strip()
        if new_word:
            self.tree.insert(new_word)
            self.entry.delete(0, tk.END)


# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = AutocompleteApp(root)
    root.mainloop()
