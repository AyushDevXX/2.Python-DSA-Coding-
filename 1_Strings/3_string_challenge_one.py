# have the function string_challenge(sen) take the sen parameter being passed and return
# the longest word in the string.if there are two or more columns that are of same length,
# return the first word from the string with that length. ignore punctuation and assume sen
# will not be empty. words may also contain numbers. for example hello world123 567

# once function is working well take the final output string and concatenate it with your
# challenge token, then replace every third character with an X

# token = "tmroz7xhf96"


def string_challenge(sen):

    sen = " ".join([st for st in sen.split(" ") if st.isalnum()])

    sen = sen.split(" ")

    largest = ""
    for word in sen:
        if len(word) > len(largest):
            largest = word

    token = "tmroz7xhf96"
    combined = largest + token

    result = ""
    for i in range(len(combined)):
        if (i + 1) % 3 == 0:
            result = result + "X"
        else:
            result = result + combined[i]

    return result, combined, token, largest

sen = "fun&!! time"
print(string_challenge(sen))
