
# ============================================================
# GOVERNMENT COLLEGE OF ENGINEERING, KARAD
# First Year (Sem - I) M. Tech. Computer Science and Engineering
# CS2110: Advanced Data Structures and Algorithms
# Student: Aditya Kiran Kumbhar
# PRN: 26261002
# EXPERIMENT 10: BRUTE FORCE PATTERN MATCHING
# ============================================================

TEXT = "AABAACAADAABAABA"
PATTERN = "AABA"


class BruteForcePatternMatching:

    def __init__(self, text=TEXT, pattern=PATTERN):
        self.text = text
        self.pattern = pattern
        self.matches = []
        self.comparisons = 0
        self.shifts = 0

    def set_text(self, text):
        self.text = text
        self.matches = []
        print("\nText updated successfully.")

    def set_pattern(self, pattern):
        self.pattern = pattern
        self.matches = []
        print("\nPattern updated successfully.")

    def reset(self):
        self.text = TEXT
        self.pattern = PATTERN
        self.matches = []
        self.comparisons = 0
        self.shifts = 0
        print("\nDefault sample restored successfully.")

    def display_data(self):
        print("\n" + "=" * 55)
        print("CURRENT PATTERN MATCHING DATA")
        print("=" * 55)
        print("Text    :", repr(self.text))
        print("Pattern :", repr(self.pattern))
        print("Text length    :", len(self.text))
        print("Pattern length :", len(self.pattern))
        print("=" * 55)

    def show_alignment(self, shift):
        m = len(self.pattern)

        print("\nShift:", shift)
        print("Text    :", self.text)
        print("Pattern :", " " * shift + self.pattern)
        print("          " + " " * shift + "^" * m)

    def search(self, show_steps=True):
        self.matches = []
        self.comparisons = 0
        self.shifts = 0

        n = len(self.text)
        m = len(self.pattern)

        print("\n" + "=" * 55)
        print("BRUTE FORCE PATTERN MATCHING")
        print("=" * 55)

        print("Text    :", repr(self.text))
        print("Pattern :", repr(self.pattern))

        if not self.pattern:
            print("\nError: Pattern cannot be empty.")
            return

        if m > n:
            print("\nPattern is longer than the text.")
            print("No match is possible.")
            return

        # Check every possible starting position.
        for i in range(n - m + 1):

            self.shifts += 1
            j = 0

            if show_steps:
                self.show_alignment(i)
                print("Comparisons:")

            # Compare characters from left to right.
            while j < m:

                self.comparisons += 1

                text_char = self.text[i + j]
                pattern_char = self.pattern[j]

                if show_steps:
                    print(
                        "  Text[{}] = {!r}  vs  Pattern[{}] = {!r}".format(
                            i + j, text_char, j, pattern_char
                        ),
                        end=""
                    )

                if text_char == pattern_char:

                    if show_steps:
                        print("  -> MATCH")

                    j += 1

                else:

                    if show_steps:
                        print("  -> MISMATCH")

                    break

            # All pattern characters matched.
            if j == m:

                self.matches.append(i)

                if show_steps:
                    print("  Pattern found at index:", i)

            elif show_steps:
                print("  Pattern not found at shift:", i)

        self.display_results()

    def display_results(self):
        print("\n" + "=" * 55)
        print("SEARCH RESULTS")
        print("=" * 55)

        print("Text              :", repr(self.text))
        print("Pattern           :", repr(self.pattern))

        if self.matches:
            print("Pattern found at  :", self.matches)
            print("Total occurrences :", len(self.matches))

            print("\nMatched substrings:")

            for position in self.matches:
                matched = self.text[
                    position:position + len(self.pattern)
                ]

                print(
                    "  Index {} : {}".format(
                        position, repr(matched)
                    )
                )
        else:
            print("Pattern found     : No")
            print("Total occurrences : 0")

        print("\nAlgorithm statistics:")
        print("Total shifts      :", self.shifts)
        print("Character comparisons:", self.comparisons)

        print("\nComplexity:")
        print("Best Case  : O(n)")
        print("Worst Case : O(n * m)")
        print("Space      : O(k) for storing k match positions")

        print("=" * 55)

    def search_quietly(self):
        self.search(show_steps=False)

    def show_visual_matches(self):
        if not self.matches:
            print("\nNo matches available. Run the search first.")
            return

        print("\nVISUAL MATCH POSITIONS")
        print("-" * 55)
        print("Text :", self.text)

        marker = [" "] * len(self.text)

        for position in self.matches:
            for i in range(len(self.pattern)):
                marker[position + i] = "^"

        print("       " + "".join(marker))
        print("Pattern:", self.pattern)

        print("Match indices:", self.matches)


def read_choice():
    while True:
        try:
            choice = input("\nEnter your choice: ").strip()

            if choice.isdigit():
                return int(choice)

            print("Please enter a valid menu number.")

        except (KeyboardInterrupt, EOFError):
            print("\nInput interrupted.")
            return 0


def main():

    matcher = BruteForcePatternMatching()

    while True:

        print("\n")
        print("=" * 60)
        print("GCOE KARAD - EXPERIMENT 10")
        print("BRUTE FORCE PATTERN MATCHING")
        print("=" * 60)

        print("1. Display current text and pattern")
        print("2. Change text")
        print("3. Change pattern")
        print("4. Run detailed pattern matching")
        print("5. Run pattern matching (without steps)")
        print("6. Display visual match positions")
        print("7. Display last search results")
        print("8. Restore default sample")
        print("9. Exit")

        choice = read_choice()

        if choice == 1:

            matcher.display_data()

        elif choice == 2:

            new_text = input(
                "\nEnter new text: "
            )

            matcher.set_text(new_text)

        elif choice == 3:

            new_pattern = input(
                "\nEnter new pattern: "
            )

            if not new_pattern:
                print("\nPattern cannot be empty.")
            else:
                matcher.set_pattern(new_pattern)

        elif choice == 4:

            matcher.search(show_steps=True)

        elif choice == 5:

            matcher.search_quietly()

        elif choice == 6:

            matcher.show_visual_matches()

        elif choice == 7:

            if matcher.matches or matcher.shifts:
                matcher.display_results()
            else:
                print("\nNo search has been performed yet.")

        elif choice == 8:

            matcher.reset()

        elif choice == 9:

            print("\nThank you!")
            print("Experiment 10 completed.")
            break

        elif choice == 0:

            print("\nProgram stopped safely.")
            break

        else:

            print("\nInvalid choice. Select 1 to 9.")

        input("\nPress ENTER to continue...")


if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\n\nProgram terminated safely.")

    except EOFError:
        print("\n\nInput stream closed. Exiting safely.")
