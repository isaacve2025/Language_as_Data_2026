import nltk
import matplotlib.pyplot as plt
from collections import Counter  #--> More reliable for word count that .count() string method

def remove_special_chars(sentences, /, chars_to_remove):
    """
    Removes all special characters in char_list from the input sentences,
    and returns the clean text.

    :char_list type: list
    :sentences type: list
    :return type: str
    """
    clean_sents=[]
    
    chars_to_remove=['.',
                 '↑', '↓', '$', '#', '(h)',
                 '<', '>', ',', '(',
                 ')', '[', ']', ':',
                 '=', '\xad', '°', '.hhh', 'hhh', 'hh',
                 '0', '1', '2', '3', '4',
                 '5', '6', '7', '8', '9']
    
    for sentence in sentences:
        for char in chars_to_remove:
            # Added .lower() string method 
            sentence=sentence.lower().replace(char, '')
    
        # Normalize whitespaces to a single one
        sentence= ' '.join(sentence.split())
        clean_sents.append(sentence)

    return clean_sents

def find_common_words(corpus, number):
    """
    Returns the top (number) most common words in the corpus.
    
    :input corpus type: list
    :input number type: int
    :return type: list
    """
    if number >= 33:
        corpus_fdist= nltk.FreqDist(corpus)
        print(f'---Words occurring 7 times or less, are not considered frequent in this corpus---')
        print(f'---The {number} most common words in the Corpus are:---')
        print(corpus_fdist.most_common(number))
    else:
        corpus_fdist= nltk.FreqDist(corpus)
        print(f'---The {number} most common words in the Corpus are:---')
        print(corpus_fdist.most_common(number))

    # Use matplotlib to adjust the graph size 
    plt.figure(figsize=(15, 5))
    corpus_fdist.plot(number)


def get_utterance_length(utterances, utt_tokens, speakers):
    """
    Calculates the average utterance length given a list of sentences and 
    another list with the tokens of those sentences
    : type: list
    : type: list
    :return type: int
    """
    averages=[]
    
    for speaker, spk_utts, spk_tokens in zip(speakers, utterances, utt_tokens):
        # The length of this list, is the exact number of utterances in the corpus
        utts=len(spk_utts)
        print(f'---Total number of utterances for {speaker} is:---', utts)
        print()
        
        # The total number of words in the corpus, is the sum of all words in all sentences
        words=len(spk_tokens)
        
        # If we divide total number of words by the number of utterances
        avg_utterance_length= words/utts
        averages.append(avg_utterance_length)
        
        print(f'---The average utterance length for {speaker} is:---', avg_utterance_length)

    plt.bar(speakers, averages, width=0.4, color=['blue', 'blue'])
    plt.ylabel('Average words per Utterance')
    plt.title('Average utterance Length by Speaker')
    plt.show()
    

def separate_function_common_words(corpus, stopw_list):
    """
    Returns two lists of function and content words
    :input corpus type: list
    :return type: list
    """
    
    # Create two empty lists for each category
    function_words=[]
    content_words=[]
    
    # Assume that if a word is in the stopword list, then, it is a function word, content word otherwise
    for word in corpus:
        if word.lower() in stopw_list:
            function_words.append(word)
        else:
            content_words.append(word)
    
    return function_words, content_words

def get_group_proportions(word_dict, corpus, title):
    """
    Plots the proportions of the words inside the the word list,
    in relation to the whole vocabulary of the corpus.

    :input word_list: type dict
    :input label: type str
    :input corpus: type list
    """
    fd_corpus=[]
    labels= list(word_dict.keys())
    
    # Count word freq in the corpus
    # lowercase the tokens for propper matching
    corpus_lower_words= [w.lower() for w in corpus]
    freq_dist= nltk.FreqDist(corpus_lower_words)

    for type, w_list in word_dict.items():
        # Count word occurrence in group
        total_target_count= sum(freq_dist[word.lower()] for word in w_list)
        
        proportion = total_target_count / len(corpus_lower_words)
        percentage = proportion * 100
        fd_corpus.append(percentage)
    
    plt.figure(figsize=(5,4))
    plt.bar(labels, fd_corpus, width=0.25, color="Blue")
    plt.ylim(0, 100)
    plt.ylabel("Percentage of Corpus")
    plt.title(title)
    plt.xticks(rotation=45, ha='right') #--> rotates the labels so that they don't pile up
    plt.tight_layout()
    plt.show()


def word_counter(words, corpus, normalized='no'):
    """
    Count the occurrences of a specific word in the corpus. If parameter normalized is set to 'yes', the function outputs the relative frequency per 100 words.

    :input word: list
    :input corpus: list 
    :return type: int
    """
    # Create a Counter instance of the corpus
    token_count= Counter(corpus)
    total_words=len(corpus)

    # Loop over each element in the input word list and print
    # the count for each
    for word in words:
        count= token_count[word]

        if normalized == 'yes':
            n_count= (count/total_words) * 100
            print(f'{word}: {n_count}')
        else:   
            print(f'{word}: {count}')
        
