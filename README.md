
## 1. Corpus overview

| Field | Value |
|---|---|
| Corpus title | "Linguistic Migrants": Cross-linguistic transfers from Dutch and Spanish into English language |
| Compiled by | Isaac Rubio Vivas (2909207) |
| Course | Language as Data, VU Amsterdam, 2026 |
| Version / last updated | v3, 21 December 2026 |
| Repository | https://github.com/isaacve2025/Language_as_Data_2026 |

## 2. Recording

| Field | Value |
|---|---|
| Date | 2 November 2026 |
| Location | Living room of a private flat, Amsterdam |
| Setting | Informal conversation over coffee; recorded with a smartphone on the table |
| Device / format | Smartphone; audio exported as .wav (48.000 kHz, stereo) |
| Total duration | 8 min 15 s |
| Transcribed portion | 4:50 (from 00:00 to 04:50) |
| Topic | Shared experiences on quiting smoking |
| Prompt given | "Let's talk about how you quit smoking." |

## 3. Participants

| | Speaker A | Speaker B |
|---|---|---|
| Name / pseudonym | Kees/ KH | Isaac/ IR |
| Age | 63 | 35 |
| Gender (self-reported) | male | male |
| First language(s) | Dutch | Spanish |
| Other languages | English, German | English, German, Dutch |
| Language of recording | English |
| Regional variety / accent | Dutch accent, highly noticeable in consonants | South-American accent (Spanish-influenced) |
| Role in the conversation | Mostly narrator | Mostly listener |

**Relationship:** Friends and Neighbors for 4 years; Isaac is the researcher and also one of the two speakers.

## 4. Consent and data protection

- Written informed consent was obtained from both participants on 2 November 2026 (signed forms stored separately, not in the repository).
- The data are used only for the Language as Data course.
- Pseudonyms are used in the transcript; names of third parties are replaced with `[NAME]`.

## 5. Transcription

| Field | Value |
|---|---|
| Tool | ELAN 7.1 |
| Tiers | `KH`, `IR` (one per speaker) |
| Conventions | Jefferson (2004); see the list of symbols below |
| Additional conventions | `heh heh` for laughter; ((puke sound)) for non-communicative sounds/ annotator comments |
| Utterance definition | Speaker statement delimited by long pauses marked by numbers in parentheses (0.6) or annotated breath and by clause boundary, marked by conjunctions and, but and so |
| Number of utterances | 67 (Kees 38, Isaac 29) |
| Tokens / types | 1,080 / 315 |
| Gold-standard transcript | Revised after A1 feedback (v2): overlaps and timed pauses added |

**Jefferson symbols used:** `(.)` `(0.5)` `[ ]` `=` `:` `↑ ↓` `(h)` `$` `.hhh` `><`

## 6. Annotation layers

### 6.1 Dialogue acts (A2)

| Field | Value |
|---|---|
| Tiers | `DialogueAct_KH`, `DialogueAct_IR` |
| Scheme | Course dialogue-act scheme, plus revised definitions (see Appendix of A2 report) |
| Unit | Utterance |
| Annotators | Isaac Rubio (author), Aysha Hermans (course partner) |
| Agreement | Cohen's κ = 0.83 (Python and ELAN), N = 67 |

### 6.2 Linguistic phenomenon (squib)

| Field | Value |
|---|---|
| Phenomenon | Cross-linguistic transfers from Dutch and Spanish into English language |
| Tiers | `AnnIR_IR_tag`, `AnnIR_KH_tag` |
| Labels | SYN_ORDER[], PREP_TRANS[], LEX_CALQUES[], PRAG_CF[] |
| Unit / span | Span level or full utterance if there are no transfers |
| Guidelines | `Annotation_guidelines_IR.pdf` (also in squib appendix) |
| Pilot |  28 items: 20 labeled spans + 8 extra candidates/ false positives across 25 utterances; discussion in RubioA3_v1_Pilot_analysis.ipynb |
| Human annotators | Isaac Rubio (author), Aysha Hermans (course partner); annotated independently |
| Agreement | Cohen's κ = 0.37, N = 22 spans |
| LLM annotation | Llama3-8B, 4-bit quantized, temperature 0, prompt in (`LLM_prompt/Rubio_A2_LLM_REVISED.ipynb`); κ with gold = 0.14 |

## 7. Files in the repository

| File | Description |
|---|---|
| `Rubio_LaD_Final squib/Original_recording_dialogue.wav` | Audio recording |
| `Rubio_LaD_Final squib/RubioA2_v1_IR.eaf` | ELAN file with all tiers (transcription, DA, phenomenon) |
| `Rubio_LaD_Final squib/Annotation_guidelines_IR.pdf` | Annotation Guidelines |
| `Rubio_LaD_Final squib/RubioA3_v1_IR.txt` / `.csv` / `.json` | Exports of the transcript |
| `Rubio_LaD_Final squib/RubioA3_v1_Pilot_analysis.ipynb` | Analysis code for the squib |
| `Rubio_LaD_Final squib/IAA_Assignment 2/RubioI_A2_v1_pythoniaa.ipynb` | Complete calculations for IAA for Human Annotators and LLM |
| `Rubio_LaD_Final squib/LLM_prompt/Rubio_A2_LLM_REVISED.ipynb` | Revised prompting and LLM annotations |

## 8. Known issues and limitations

- The researcher is also a participant, which may affect how natural the conversation is and how it is annotated.

## 9. Change log

| Date | Change |
|---|---|
| 02 Nov 2026 | v1: recording and A1 transcript |
| 01 Dec 2026 | v2: transcript revised; dialogue-act tiers added (A2) |
| 21 Dec 2026 | v3: phenomenon tiers, gold labels and LLM annotation added (squib) |
