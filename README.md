This python script uses Pubtator3 to gather articles relevant to a term and finds the number of matches of a search term.

The variables are:
- relevant_text: STRING used to find relevant articles using Pubtator3 API.
- pages: INTEGER used to determine how many pages of search results to get for relevant articles.
- search_text: STRING used to count number of matches in each relevant article.

Here is an example with the generated bar graph:
- relevant_text = "bioinformatics"
- pages = 5
- search_text = "cancer"

![alt text](Figure_1.png)

**Note that going through each article will take 1 second as there is a sleep timer set. This is to prevent overloading the API.

Chih-Hsuan Wei, Robert Leaman, Zhiyong Lu (2016). Beyond accuracy: Creating interoperable and s calable text mining web services, Bioinformatics, DOI:10.1093/bioinformatics/btv760.