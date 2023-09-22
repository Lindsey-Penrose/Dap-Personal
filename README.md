# Data Analytics with Python Curriculum

## - [Syllabus]()

## - [Addendum of Resources](AddendumOfResources/AddendumOfResources.md)

## How to view the curriculum in presentation slides format

- RISE slides: Sections03, Section04, Section06
- Marp slides: Section07, Section08, Section09

#### RISE

- The python lessons are written in a Jupyter Notebook file and they are also formated for a jupyter notebook extension called RISE, which is a reveal.js-based presentation format. This format allows for live coding within the presentation. 

- If you are interested in viewing the python lessons in this presentation format there are a few things that you need to install. 

NOTE: Rise extension only applies to .ipynb files

##### Instructions

1. If you have not already done so you will need to install jupyter notebooks  by entering the following command in your terminal: ```pip install jupyter```

2. You will then need to install the RISE extension by entering the folllowing command in your terminal: ```pip install RISE```
3. To start jupyter notebooks: In your terminal, navigate to the desired location in your local copy of the dap-curriculum. Then type the following command in the terminal: ```jupyter notebook```. Your web browser should open up a window with the current directory. Choose the file you are looking to open. 
4. Once you open the file in jupyter notebook, You will have an icon (see below) on your jupyter notebook file. This icon is the icon you press to “view slideshow.” 

<img src="images/readme/riseimage_1.png">

5. Below is the first slide of 3.1 lesson in the presentation mode: 
    1. This button on the image will take you out of presentation mode 
    2. This button will bring up a window of important shortcuts 
    3. You can use the arrows to navigate if you would like. You may see an arrow pointing down and that indicates a “sub-slide” or child-slide
    4. To view the speaker notes presentation window press your “t” key for this to appear.

<img src = "images/readme/riseimage_2.png">



#### Marp Slides

- Section 07-09 markdown slides (.md) are formated for a vs code extension called MARP, which is a markdown presentation ecosystem (https://github.com/marp-team/marp)

1. Download the marp extension in vscode:
    - VS Marketplace Link: https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode

2. You will see the following header on MARP enabled Markdown documents:
      ```m
        ---
        marp : true
        author : David Mangano
        theme: default
        paginate: true
        ---
        <style>
        :root {
            color: #363A3F;
            background-color: #F6F8F9;
            background-image: url(‘https://savvycoders.com/wp-content/uploads/2018/08/SavvyCoders-Horizontal-Color-Logo_1@3x.png’);
            background-repeat: no-repeat;
            background-position-x: 975px;
            background-position-y: 25px;
            background-size: 20%;
        }
        h1 {
            color: #07C4DD;
        }
        </style>

    ```
- NOTE: if the above header is not on the markdown, you will not be able to export the slide deck


3. Export slides
    1. you will press either the F1 key or Ctrl/Cmd +shift+P to access the command palette in vscode
    2. once you are in the command palatte:
        - search for: > Marp: Export Slide Deck
        - you can choose to export the markdown presentation in one of the following options:
            - PDF slide deck, HTML slide deck, powerpoint presentation, amoung others... these are the most common.

## Section 0: **Setting-up Your Development Environment**

- [0.1 - Local Development Environment](Section00/0.1-Local-dev-environment.md)
- [0.1.1 - GitHub SSH Key Instructions](Section00/0.1.1-GitHub_SSH_Key.md)

## Section 1: **Agile and Project/Capstone Planning**

- 1.1 - ICAgile Agile Fundamentals
- [1.4.1 - Resumes, Linkedin & Elevator Pitch](Section01/1.4.1-Resumes-Linkedin-Elevator-Pitch.md)
- [1.4.2 - Career Materials](Section01/1.4.2-CareerMaterialsLinks.md)
- [1.5.1 - Version Control with Git and GitHub](Section01/1.5.1-GitandGitHub.md)
- [1.5.2 - Essential Development Tools](Section01/1.5.2-EssentialDevTools.md)
- [Section 1 - Homework](Section01/01-Homework.md)

## Section 2: **Data Analytics & Excel**

- [2.1 - Why Data Analytics/Data Wrangling](Section02/2.1-IntroToDataAnalytics.md)
- [2.1 - Class Project](Section01/1.5-ClassProject.md)
- [2.2 - DAP and Excel](Section02/2.2-DAPandExcel.md)
- [2.2 - Class Project](Section02/2.1-ClassProject.md)
- [Section 2 - Homework](Section02/02-Homework.md)
