# TODO: Int to Str func



class Main:
    def __init__(self, num: int | str | float, usd: bool = True):
        # Sanitize and store input
        self.number_input: str = str(num)
        self.__is_usd: bool = usd

        # Derived properties
        self.__bin_size: int = 3 if self.__is_usd else 2
        self.__input_len: int = len(self.number_input)
        self.__first_bin_len: int = self.__input_len % self.__bin_size
        self.__total_bins: int = (
            self.__input_len + self.__bin_size - 1
        ) // self.__bin_size

    def __setattr__(self, name: str, value, /) -> None:
        if name == "number_input":
            if isinstance(value, float):
                value = int(value)
            value = "".join(ch for ch in str(value) if ch not in ['_', ',', ' '])
            if not value.isdigit():
                raise ValueError(
                    f"Invalid input '{value}'. This field accepts only integers."
                )
            super().__setattr__(name, value)
        else:
            super().__setattr__(name, value)

    def translate(self) -> str:
        num = int(self.number_input)
        if num == 0:
            return "zero"

        # --- Dictionaries ---
        ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
        teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
                 "sixteen", "seventeen", "eighteen", "nineteen"]
        tens = ["", "", "twenty", "thirty", "forty", "fifty",
                "sixty", "seventy", "eighty", "ninety"]

        magnitudes_usd = ["", "thousand", "million", "billion", "trillion"]
        magnitudes_inr = ["", "thousand", "lakh", "crore", "arab", "kharab"]

        magnitudes = magnitudes_inr if not self.__is_usd else magnitudes_usd

        # --- Helper for 3-digit numbers ---
        def translate_hundreds(n: int) -> str:
            parts = []
            hundred, rem = divmod(n, 100)
            if hundred:
                parts.append(ones[hundred] + " hundred")
                if rem:
                    parts.append("and")
            if 10 <= rem < 20:
                parts.append(teens[rem - 10])
            else:
                ten, one = divmod(rem, 10)
                if ten:
                    parts.append(tens[ten])
                if one:
                    parts.append(ones[one])
            return " ".join(parts).strip()

        # --- USD translation ---
        if self.__is_usd:
            words = []
            chunk_index = 0
            while num > 0:
                num, chunk = divmod(num, 1000)
                if chunk:
                    chunk_words = translate_hundreds(chunk)
                    if magnitudes[chunk_index]:
                        chunk_words += f" {magnitudes[chunk_index]}"
                    words.append(chunk_words)
                chunk_index += 1
            return " ".join(reversed(words)).strip()

        # --- INR translation ---
        else:
            words = []

            # Handle first 3 digits (hundreds)
            last_three = num % 1000
            num //= 1000
            if last_three:
                words.append(translate_hundreds(last_three))

            # Now handle pairs (thousands, lakhs, crores, etc.)
            index = 1
            while num > 0:
                num, chunk = divmod(num, 100)
                if chunk:
                    chunk_words = translate_hundreds(chunk)
                    if index < len(magnitudes):
                        chunk_words += f" {magnitudes[index]}"
                    words.append(chunk_words)
                index += 1

            return " ".join(reversed(words)).strip()


# test
print('-'*25 + '\nTest\n' + '-'*25)
inr = 100_000
test_amount_usd = inr // 85
print(f"{inr=}")
print(f"{test_amount_usd=} usd")
test = Main(test_amount_usd)
print( test.translate() )

# --------------------
print('\n' + '-'*25 + '\nTest\n' + '-'*25)
usd_02 = 100_000
inr = usd_02 * 85
print(f"{usd_02=}")
test2 = Main(inr, False)
print( test2.translate() )
