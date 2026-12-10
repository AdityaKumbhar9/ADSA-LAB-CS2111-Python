
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 13: HUFFMAN CODING USING A MIN-HEAP
# ============================================================

import heapq
from collections import Counter


class Node:

    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


class HuffmanCoding:

    def __init__(self, text="karad engineering college"):
        self.text = text
        self.frequency = {}
        self.codes = {}
        self.root = None
        self.encoded = ""
        self.merge_steps = []

    def set_text(self, text):
        self.text = text
        self.reset_results()
        print("\nInput text updated successfully.")

    def reset_results(self):
        self.frequency = {}
        self.codes = {}
        self.root = None
        self.encoded = ""
        self.merge_steps = []

    def reset(self):
        self.text = "karad engineering college"
        self.reset_results()
        print("\nDefault sample restored successfully.")

    def display_text(self):
        print("\n" + "=" * 55)
        print("CURRENT INPUT DATA")
        print("=" * 55)
        print("Text:", repr(self.text))
        print("Length:", len(self.text), "characters")
        print("=" * 55)

    # --------------------------------------------------------
    # STEP 1: CALCULATE CHARACTER FREQUENCIES
    # --------------------------------------------------------

    def calculate_frequencies(self):

        self.frequency = Counter(self.text)

        print("\nCHARACTER FREQUENCIES")
        print("-" * 40)

        if not self.frequency:
            print("No characters available.")
            return

        for char, count in sorted(self.frequency.items()):
            display = repr(char)
            print("{:<12} : {}".format(display, count))

    # --------------------------------------------------------
    # STEP 2: BUILD HUFFMAN TREE USING MIN-HEAP
    # --------------------------------------------------------

    def build_tree(self, show_steps=True):

        if not self.text:
            print("\nError: Input text cannot be empty.")
            return False

        self.reset_results()
        self.frequency = Counter(self.text)

        heap = []
        serial = 0

        print("\n" + "=" * 55)
        print("HUFFMAN MIN-HEAP CONSTRUCTION")
        print("=" * 55)

        # Insert leaf nodes into the min-heap.
        for char, count in self.frequency.items():

            node = Node(count, char)

            heapq.heappush(
                heap,
                (count, serial, node)
            )

            serial += 1

            if show_steps:
                print(
                    "Insert:",
                    repr(char),
                    "| Frequency:",
                    count
                )

        # Combine two minimum-frequency nodes.
        while len(heap) > 1:

            f1, _, left = heapq.heappop(heap)
            f2, _, right = heapq.heappop(heap)

            parent = Node(
                f1 + f2,
                None,
                left,
                right
            )

            if show_steps:
                print(
                    "\nRemove minimum nodes:",
                    f1,
                    "and",
                    f2
                )

                print(
                    "Combine:",
                    f1,
                    "+",
                    f2,
                    "=",
                    parent.freq
                )

            self.merge_steps.append(
                (f1, f2, parent.freq)
            )

            heapq.heappush(
                heap,
                (parent.freq, serial, parent)
            )

            serial += 1

        self.root = heap[0][2]

        print("\nHuffman tree constructed successfully.")

        return True

    # --------------------------------------------------------
    # STEP 3: GENERATE HUFFMAN CODES
    # --------------------------------------------------------

    def generate_codes(self, node, prefix=""):

        if node is None:
            return

        # Leaf node contains a character.
        if node.char is not None:

            self.codes[node.char] = prefix or "0"
            return

        # Left edge = 0
        self.generate_codes(
            node.left,
            prefix + "0"
        )

        # Right edge = 1
        self.generate_codes(
            node.right,
            prefix + "1"
        )

    def display_codes(self):

        if not self.codes:
            print("\nGenerate Huffman codes first.")
            return

        print("\nHUFFMAN CODES")
        print("-" * 45)

        for char in sorted(self.codes):

            print(
                "{:<12} : {}".format(
                    repr(char),
                    self.codes[char]
                )
            )

    # --------------------------------------------------------
    # STEP 4: ENCODE INPUT TEXT
    # --------------------------------------------------------

    def encode_text(self):

        if not self.root:
            print("\nBuild the Huffman tree first.")
            return

        self.encoded = "".join(
            self.codes[char]
            for char in self.text
        )

        print("\nHUFFMAN ENCODING")
        print("-" * 45)
        print("Original text :", repr(self.text))
        print("Encoded string:", self.encoded)
        print("Encoded bits  :", len(self.encoded))

    # --------------------------------------------------------
    # STEP 5: DECODE ENCODED DATA
    # --------------------------------------------------------

    def decode_text(self):

        if not self.root or not self.encoded:
            print("\nEncode the text first.")
            return

        # Special handling for a single unique character.
        if self.root.char is not None:

            decoded = self.root.char * len(self.encoded)

        else:

            decoded = ""
            current = self.root

            for bit in self.encoded:

                if bit == "0":
                    current = current.left
                else:
                    current = current.right

                if current.char is not None:

                    decoded += current.char
                    current = self.root

        print("\nHUFFMAN DECODING")
        print("-" * 45)
        print("Encoded data :", self.encoded)
        print("Decoded text :", repr(decoded))
        print("Original text:", repr(self.text))
        print(
            "Verification :",
            "SUCCESS" if decoded == self.text else "FAILED"
        )

    # --------------------------------------------------------
    # STEP 6: DISPLAY COMPRESSION STATISTICS
    # --------------------------------------------------------

    def compression_statistics(self):

        if not self.encoded:
            print("\nEncode the text first.")
            return

        original_bits = len(self.text) * 8
        encoded_bits = len(self.encoded)
        saved_bits = original_bits - encoded_bits

        if original_bits:
            saving_percentage = (
                saved_bits / original_bits
            ) * 100
        else:
            saving_percentage = 0

        print("\n" + "=" * 55)
        print("COMPRESSION STATISTICS")
        print("=" * 55)

        print("Original text length :", len(self.text))
        print("Unique characters    :", len(self.frequency))
        print("Original size        :", original_bits, "bits")
        print("Encoded size         :", encoded_bits, "bits")
        print("Bits saved           :", saved_bits)
        print("Space saving         : {:.2f}%".format(
            saving_percentage
        ))

        if encoded_bits:
            print("Compression ratio    : {:.2f}:1".format(
                original_bits / encoded_bits
            ))

        print("\nNote: Original size assumes 8 bits per character.")
        print("Encoded size excludes the Huffman tree and metadata.")
        print("=" * 55)

    # --------------------------------------------------------
    # COMPLETE EXECUTION
    # --------------------------------------------------------

    def run_complete(self, show_steps=True):

        if not self.build_tree(show_steps):
            return

        self.generate_codes(self.root)

        self.display_codes()
        self.encode_text()
        self.decode_text()
        self.compression_statistics()


# ============================================================
# MAIN MENU
# ============================================================

def read_choice():

    while True:

        try:

            value = input("\nEnter your choice: ").strip()

            if value.isdigit():
                return int(value)

            print("Enter a valid menu number.")

        except (KeyboardInterrupt, EOFError):
            return 0


def main():

    huffman = HuffmanCoding()

    while True:

        print("\n")
        print("=" * 60)
        print("GOVERNMENT COLLEGE OF ENGINEERING, KARAD")
        print("EXPERIMENT 13: HUFFMAN CODING USING A MIN-HEAP")
        print("=" * 60)

        print("1. Display current input text")
        print("2. Change input text")
        print("3. Display character frequencies")
        print("4. Build Huffman tree")
        print("5. Generate Huffman codes")
        print("6. Encode input text")
        print("7. Decode encoded text")
        print("8. Display compression statistics")
        print("9. Run complete Huffman coding")
        print("10. Restore default sample")
        print("11. Exit")

        choice = read_choice()

        if choice == 1:

            huffman.display_text()

        elif choice == 2:

            new_text = input("\nEnter text to encode: ")
            huffman.set_text(new_text)

        elif choice == 3:

            if not huffman.text:
                print("\nInput text is empty.")
            else:
                huffman.calculate_frequencies()

        elif choice == 4:

            huffman.build_tree(show_steps=True)

        elif choice == 5:

            if not huffman.root:
                print("\nBuild the Huffman tree first.")
            else:
                huffman.generate_codes(huffman.root)
                huffman.display_codes()

        elif choice == 6:

            huffman.encode_text()

        elif choice == 7:

            huffman.decode_text()

        elif choice == 8:

            huffman.compression_statistics()

        elif choice == 9:

            huffman.run_complete(show_steps=True)

        elif choice == 10:

            huffman.reset()

        elif choice == 11:

            print("\nExperiment 13 completed successfully.")
            print("Thank you!")
            break

        elif choice == 0:

            print("\nProgram stopped safely.")
            break

        else:

            print("\nInvalid choice. Select between 1 and 11.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram terminated safely.")
