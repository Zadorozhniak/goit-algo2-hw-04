class Trie:

    def __init__(self):
        self.root = {}

    def put(self, key: str, value):
        """Вставляє слово key зі значенням value у дерево."""
        node = self.root
        for ch in key:
            if ch not in node:
                node[ch] = {}
            node = node[ch]
        node['value'] = value   # Позначаємо кінець слова

    def get(self, key: str):
        """Повертає значення для слова key або None, якщо слово відсутнє."""
        node = self.root
        for ch in key:
            if ch not in node:
                return None
            
            node = node[ch]
        return node.get('value')


class Homework(Trie):

    def count_words_with_suffix(self, pattern: str) -> int:

        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")

        count = 0

        def dfs(node, current_word):
            nonlocal count
            # Якщо поточний вузол є кінцем слова
            if 'value' in node and current_word.endswith(pattern):
                count += 1
            # Рекурсивний обхід усіх дітей
            for ch, child in node.items():
                if ch != 'value':
                    dfs(child, current_word + ch)

        dfs(self.root, "")
        return count

    def has_prefix(self, prefix: str) -> bool:

        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")

        node = self.root
        for ch in prefix:
            if ch not in node:
                return False
            node = node[ch]

        # Перевіряємо, чи є в піддереві хоча б одне слово
        def has_word(n):
            if 'value' in n:
                return True
            for ch, child in n.items():
                if ch != 'value' and has_word(child):
                    return True
            return False

        return has_word(node)


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1      # apple
    assert trie.count_words_with_suffix("ion") == 1    # application
    assert trie.count_words_with_suffix("a") == 1      # banana
    assert trie.count_words_with_suffix("at") == 1     # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True   # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True   # banana
    assert trie.has_prefix("ca") == True    # cat

    print("Усі тести пройдено успішно!")