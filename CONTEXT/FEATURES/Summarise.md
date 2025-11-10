### Summarise emails

**Description:** Automatically summarize from weekly school emails

**Output**
When the application checks for new emails from the school sender's email address
And one of the PDFs attached contains the lunch menu
Then extract the relevant information from the PDF for the child's school level
And send it to the configured communication channel

**Internals**
- Emails are fetched from the configured school email address
- The relevant informations are extracted from the PDF using LLM
- Only relevant information is included based on child's school level
- Summary is delivered through the communication channel


*** Summarise emails - step 1
Description: Fetch emails from the school email address

*** Summarise emails - step 2
Description: Extract body of the email

*** Summarise emails - step 3
Description: Summarise the body of the email using LLM
I want to use ollama locally, not sure about which model yet. OllamaSummariser can be the adapter. The prompt should be part of the domain.

*** Summarise emails - step 4
Description: Send the summary to telegram

*** Summarise emails - step 5
Description: Extract attachments from the school email address
In this step we will extract the attachments from the email. We only care about pdf attachments and we need to extract them in order to send the content to the LLM. We are not going to send the attachments to the LLM yet.
PDF might have images so we need a library to convert pdf to text. We can use pdfplumber for this. To test this step before sending to the LLM we should output the text content of the pdf into a file so we can easily debug it.

*** Summarise emails - step 6
Description: Summarise the extracted attachments using LLM

*** Summarise emails - step 7
Description: Send the summary to the configured communication channel

*** Summarise emails - step 8
Description: Combine all emails into one summary
