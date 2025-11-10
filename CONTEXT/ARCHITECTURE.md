## Architecture Style
This project uses an hexagonal architecture style.

## Layers
- Domain
- Application
- Adapters

### Domain
The domain defines the terminology and business rules. At the moment, in the domain there will be the instructions to extract the summary based on input parameters. The domains knows how to extract the data and to format it for the user.

#### Domain terminology
##### School Email
This is the email configured that the application is fetching from. The application will be configured to react to new emails coming from the school email sender

##### Summary
This is the summary specific to the relevant child class of the parents.

##### Lunch Menu
The lunch menu present in the email attachment.

##### Communication channel
This is the communication channel used to send the summary to the user.

### Application
The application is responsible to:
1. Fetch new emails from the configured school email address
2. Extract lunch menu content from PDF attachments using a summariser with the appropriate prompt
3. Filter the content by the child's school level
4. Send the filtered lunch menu to the user's communication channel

### Adapters
#### Email
At the moment it only supports Gmail. It is configured through OAuth2.

#### Communication Channel
At the moment it only supports Telegram.

#### Summariser
Ollama model
(still need to be decided)

#### Lunch Menu
The lunch menu is present in the email attachment
