**General**
-

XDriver was implemented as part of our project:

**_The Cookie Hunter: Automated Black-box Auditing for Web Authentication and Authorization Flaws_, CCS '20**

More information can be found [here](https://www.cs.uic.edu/~cookie-hijacker/).

If you use XDriver for your research please [cite](https://www.cs.uic.edu/~cookie-hijacker/data/bibtex.bib) our paper.

**Overview**
-

This tool was implemented to ease and enhance interaction with websites, as well as to provide a number of auxiliary mechanisms. Some of the main features are:
- **Generic browser configuration**
    - Cross-browser support -- Chrome, Firefox, Opera
    - High-level abstractions for browser arguments -- E.g. supress SSL errors, disable notifications etc.
    - Virtual display -- Useful for systems without a physical monitor
- **Robustness**
    - Stale element handling -- Transparently tries to restore elements that became stale due to various reasons (e.g. redirections, crashes)
    - Crash recovery -- Transparently restores the browser instance in case of a crash and maintains state
    - Retry -- Retries an operation that was interrupted by an exception that was handled (e.g. a browser crash)
- **Auxiliary functionality**
    - Configurable crawler -- Simple built-in crawler with several options, such as crawl depth, BFS/DFS, list of regexes for URLs to (not) follow etc.
    - Form filler -- Given a form element, it tries to assign labels to each input element and based on those assign a likely appropriate value using the [Faker](https://faker.readthedocs.io/en/master/) package
    - Misc -- More aux methods, e.g. collect all third-party scripts, get all account related forms etc.
- **Internal proxy**
- **Security policies evaluation**


* `pip install -r requirements.txt`
* `./setup.sh`
