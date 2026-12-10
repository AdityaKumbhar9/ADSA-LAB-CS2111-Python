
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 11: BOYER-MOORE PATTERN MATCHING
# BAD-CHARACTER HEURISTIC
# ============================================================

TEXT = "ABACAABACCABACABAABB"
PATTERN = "ABAC"


class BoyerMoore:

    def __init__(self, text=TEXT, pattern=PATTERN):
        self.text = text
        self.pattern = pattern
        self.matches = []
        self.comparisons = 0
        self.shifts = 0
        self.last = {}

    def set_text(self, text):
        self.text = text
        self.matches = []
        self.comparisons = 0
        self.shifts = 0
        print("\nText updated successfully.")

    def set_pattern(self, pattern):
        if not pattern:
            print("\nPattern cannot be empty.")
            return

        self.pattern = pattern
        self.matches = []
        self.comparisons = 0
        self.shifts = 0
        print("\nPattern updated successfully.")

    def reset(self):
        self.text = TEXT
        self.pattern = PATTERN
        self.matches = []
        self.comparisons = 0
        self.shifts = 0
        self.last = {}
        print("\nDefault sample restored successfully.")

    def display_data(self):
        print("\n" + "=" * 55)
        print("CURRENT DATA")
        print("=" * 55)
        print("Text    :", repr(self.text))
        print("Pattern :", repr(self.pattern))
        print("Text length    :", len(self.text))
        print("Pattern length :", len(self.pattern))
        print("=" * 55)

    def build_bad_character_table(self):
        self.last = {}

        for i, char in enumerate(self.pattern):
            self.last[char] = i

        print("\nBAD-CHARACTER LAST OCCURRENCE TABLE")
        print("-" * 40)

        for char, index in self.last.items():
            print("{!r} : {}".format(char, index))

        if not self.last:
            print("No entries.")

    def search(self, show_steps=True):

        self.matches = []
        self.comparisons = 0
        self.shifts = 0

        text = self.text
        pattern = self.pattern

        n = len(text)
        m = len(pattern)

        print("\n" + "=" * 60)
        print("BOYER-MOORE PATTERN MATCHING")
        print("BAD-CHARACTER HEURISTIC")
        print("=" * 60)

        print("Text    :", repr(text))
        print("Pattern :", repr(pattern))

        if not pattern:
            print("\nError: Pattern cannot be empty.")
            return

        if m > n:
            print("\nPattern is longer than the text.")
            print("No match possible.")
            return

        # Build last occurrence table.
        self.build_bad_character_table()

        shift = 0

        print("\nSEARCH PROCESS")
        print("-" * 60)

        while shift <= n - m:

            self.shifts += 1
            j = m - 1

            if show_steps:
                print("\nShift position:", shift)
                print("Text    :", text)
                print("Pattern :", " " * shift + pattern)

            # Compare pattern from right to left.
            while j >= 0:

                self.comparisons += 1

                text_char = text[shift + j]
                pattern_char = pattern[j]

                if show_steps:
                    print(
                        "Compare Pattern[{}] = {!r} "
                        "with Text[{}] = {!r}".format(
                            j,
                            pattern_char,
                            shift + j,
                            text_char
                        ),
                        end=""
                    )

                if pattern_char == text_char:

                    if show_steps:
                        print(" -> MATCH")

                    j -= 1

                else:

                    if show_steps:
                        print(" -> MISMATCH")

                    break

            # All characters matched.
            if j < 0:

                self.matches.append(shift)

                if show_steps:
                    print("\nPattern found at index:", shift)

                # Shift after a complete match.
                # This also allows overlapping matches.
                next_char_index = shift + m

                if next_char_index < n:
                    next_char = text[next_char_index]
                    move = m - self.last.get(next_char, -1)
                else:
                    move = 1

                if show_steps:
                    print("Next alignment shift:", move)

                shift += max(1, move)

            else:

                bad_char = text[shift + j]

                # Bad-character shift formula.
                last_position = self.last.get(bad_char, -1)
                move = max(1, j - last_position)

                if show_steps:
                    print("\nMismatch character:", repr(bad_char))
                    print("Mismatch text index:", shift + j)
                    print("Last occurrence in pattern:", last_position)
                    print("Shift calculation: max(1, {} - {})".format(
                        j, last_position
                    ))
                    print("Shift by:", move)

                shift += move

        self.display_results()

    def display_results(self):

        print("\n" + "=" * 60)
        print("FINAL SEARCH RESULTS")
        print("=" * 60)

        print("Text    :", repr(self.text))
        print("Pattern :", repr(self.pattern))

        if self.matches:

            print("\nPattern found at indices:", self.matches)
            print("Total occurrences:", len(self.matches))

            print("\nMatched substrings:")

            for position in self.matches:
                matched = self.text[
                    position:position + len(self.pattern)
                ]

                print("Index {} : {}".format(position, repr(matched)))

        else:

            print("\nNo match found.")
            print("Total occurrences: 0")

        print("\nALGORITHM STATISTICS")
        print("-" * 40)
        print("Total alignments :", self.shifts)
        print("Character comparisons:", self.comparisons)

        print("\nTIME COMPLEXITY")
        print("Best Case  : O(n/m) approximately for favorable patterns")
        print("Worst Case : O(n * m) for this basic heuristic")
        print("Space      : O(k) for the bad-character table")

        print("=" * 60)

    def show_visual_matches(self):

        if not self.matches:
            print("\nNo matches available. Run the search first.")
            return

        marker = [" "] * len(self.text)

        for position in self.matches:
            for i in range(len(self.pattern)):
                marker[position + i] = "^"

        print("\nVISUAL MATCH POSITIONS")
        print("-" * 55)
        print("Text :", self.text)
        print("       " + "".join(marker))
        print("Pattern:", self.pattern)
        print("Indices:", self.matches)

    def show_last_results(self):

        if self.shifts == 0:
            print("\nNo search has been performed yet.")
        else:
            self.display_results()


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

    bm = BoyerMoore()

    while True:

        print("\n")
        print("=" * 60)
        print("GOVERNMENT COLLEGE OF ENGINEERING, KARAD")
        print("EXPERIMENT 11: BOYER-MOORE PATTERN MATCHING")
        print("=" * 60)

        print("1. Display current text and pattern")
        print("2. Change text")
        print("3. Change pattern")
        print("4. Run detailed Boyer-Moore search")
        print("5. Run search without detailed steps")
        print("6. Display visual match positions")
        print("7. Display last search results")
        print("8. Restore default sample")
        print("9. Exit")

        choice = read_choice()

        if choice == 1:

            bm.display_data()

        elif choice == 2:

            new_text = input("\nEnter new text: ")
            bm.set_text(new_text)

        elif choice == 3:

            new_pattern = input("\nEnter new pattern: ")
            bm.set_pattern(new_pattern)

        elif choice == 4:

            bm.search(show_steps=True)

        elif choice == 5:

            bm.search(show_steps=False)

        elif choice == 6:

            bm.show_visual_matches()

        elif choice == 7:

            bm.show_last_results()

        elif choice == 8:

            bm.reset()

        elif choice == 9:

            print("\nExperiment 11 completed successfully.")
            print("Thank you!")
            break

        elif choice == 0:

            print("\nProgram stopped safely.")
            break

        else:

            print("\nInvalid choice. Select between 1 and 9.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram terminated safely.")
