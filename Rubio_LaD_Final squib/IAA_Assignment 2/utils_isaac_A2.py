import nltk
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt
from collections import Counter  #--> More reliable for word count that .count() string method
import csv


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

def get_group_proportions(word_dict, corpus):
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
    plt.title(f"Proportion of Function vs Content Words")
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
        

def generate_conf_matrix(gold, pred):
    """
    Displays a Confussion Matrix for a classifier,
    taking its gold and predicted labels as input, 
    using the confusion_matrix() function from
    sklearn.metrics module. 

    :gold type: list
    :pred type: list
    :return type: None
    """
    # Create an empty list containing all the labels
    all_tags = sorted(list(set(gold + pred)))

    # Create a confusion matrix instance 
    cf_matrix_svm = confusion_matrix(gold, pred, labels=all_tags)
    print(cf_matrix_svm)
    display = ConfusionMatrixDisplay(confusion_matrix=cf_matrix_svm, display_labels=all_tags)
    
    display.plot(xticks_rotation=45)    #--> Rotates tags so they don't pile up 
    plt.xticks(ha='right')
    plt.show()


def extract_dialogue_acts(filepath):
    """
    Extracts Dialogue Acts from ELAN exported files where the utterances and 
    Dialogue Act labels were kept in the same column. Returns two lists with
    utterances and other with the labels

    :filepath type: str 
    :rtype: list
    """
    utterances= []
    d_acts= []
    
    # Use context manager to open and read csv file
    with open(filepath, 'r', encoding='utf-8') as infile:
        reader= csv.reader(infile)

        # Loop over the rows insithe the file 
        for row in reader:
            tier= row[0]                   #--> Takes the first element of each row, the tier name
            annotation= row[-1].strip()    #--> takes the last 'column' of each row, the annotation
    
            if tier in ['KH', 'IR']:
                utterances.append(annotation)
            elif tier.startswith('DialogueAct'):
                d_acts.append(annotation)

    return utterances, d_acts



def extract_pilot_annotations(filepath):
    """
    Extracts Pilot annotations from ELAN exported files where the utterances and 
    Dialogue Act and pilot labels were kept in the same column. Returns two lists with
    utterances and other with the labels

    :filepath type: str 
    :rtype: list
    """
    utterances= []
    pilot_labels= []
    
    # Use context manager to open and read csv file
    with open(filepath, 'r', encoding='utf-8') as infile:
        reader= csv.reader(infile)

        # Loop over the rows insithe the file 
        for row in reader:
            tier= row[0]                   #--> Takes the first element of each row, the tier name
            annotation= row[-1].strip()    #--> takes the last 'column' of each row, the annotation
    
            if tier in ['KH', 'IR']:
                utterances.append(annotation)
                pilot_labels.append('NONE')
       
            elif tier.startswith('Pilot_'):
                # Append the label to the last utterance's list.
                pilot_labels[-1]= annotation #--> overwrites the last value if there is indeed a pilot label. 


    return utterances, pilot_labels

def plot_label_assignment(pred1, pred2, label1, label2):
    """
    This function plots a bar chart to represent the label usage per annotator, for two different annotators.
    It doesn't show how many times an annotator assigned a label correctly, 
    but how many times the annotator assigned a label in comparison to the other. 
    It takes as input the prediction lists from each annotator and the names to be given to each bar. 
    """

    # First, we need to get the label counts for each annotator 
    antt1_counts=[]
    antt2_counts=[]
    labels= sorted(set(pred1 + pred2))
    for label in labels:
        antt1_counts.append(pred1.count(label))
        antt2_counts.append(pred2.count(label))
    
    # According to the number of unique labels, 
    # divide the horizontal axis accordingly
    x = np.arange(len(labels))
    width= 0.35 #--> This is the width of the bars

    # Allign the border of each bar side by side
    plt.bar(x - width / 2, antt1_counts, width, label= label1)
    plt.bar(x + width / 2, antt2_counts, width, label= label2)

    # Plot the full graph
    plt.xticks(x, labels, rotation=45, ha='right') #--> This avoids the label names pilling up or looking messy. 
    plt.ylabel('Count')
    plt.title('Label Usage per Annotator')
    plt.legend()
    plt.tight_layout()  # --> This adjust the size of the graph, so that the names are not cut off. 
    plt.show()



def extract_LLM_pilot(filepath):
    """
    This function extracts the pilot labels generated by the 
    LLM and returns a list. Takes the filepath were the .csv file is stored

    :input filepath: Location of the file were the LLM predictions are stored. 
    :type filepath: str
    :rtype: list
    """
    # Create empty lists for each element to be returned 
    utterances=[]
    pilot_labels=[]

    # Use context manager to open and read the file:
    with open(filepath, 'r', encoding='utf-8') as infile:
        reader= csv.reader(infile)

        # Loop over the lines in the file
        for row in reader:
            if len(row)>0:                  #--> Skips empty lines
                utts= row[1]
                annotation= row[-1].strip()  #--> this is to remove leading and trailing whitespace
                
                utterances.append(utts)
                pilot_labels.append(annotation)

    return utterances, pilot_labels


def generate_clf_report(gold, pred):
    """
    Returns a formatted text grid with Precision, Recall,
    F1-Score and averaged macro and micro scores for a classifier, 
    taking its gold and predicted labels as input, using the 
    classification_report() function from sklearn.metrics module.

    :gold type: list
    :pred type: list
    :return type: str
    """
    
    report = classification_report(gold, pred,digits = 3, 
                                   zero_division=0)
    print(report)