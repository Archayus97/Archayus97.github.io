# [**CS-499 ePortfolio**](https://github.com/Archayus97/Archayus97.github.io/tree/main)

## **Table of Contents**
1. [Introduction](#introduction)
2. [Self-Assessment](#self-assessment)
3. [Artifact](#artifact)
4. [Code Review](#code-review)
5. [Enhancement One](#enhancement-one)
6. [Enhancement Two](#enhancement-two)
7. [Enhancement Three](#enhancement-three)

## **Introduction** 
Hello! My name is Austin Leaverton. I am an Honor Roll student at Southern New Hampshire University. I'm on track to finish SNHU's Computer Science Program in December 2026, and plan to pursue a role in Cybersecurity. I created this GitHub page to showcase the skills and abilities I've acquired since starting the Computer Science program in 2022. 

## **Self-Assessment**
Completing the Computer Science Program at SNHU has altered my approach for the better in many aspects, including problem-solving and creating resilient, secure, and concise software solutions. By building this ePortfolio, it allowed me to showcase my substantial growth from beginning to understand logic, all the way to developing full-stack applications. This demonstrates my readiness to pursue the technology industry during the next chapter of my life. This program gives me the capabilities to hit the ground running when entering my next role in Cybersecurity, showing my understanding of how software, databases, and networks are built from the ground up.

Throughout this program, I’ve taken many courses that have given me an ever-expanding list of skill sets. In CS-250 (Software Development Lifecycle), I acquired experience in collaborating in a team environment. In that course, I was able to compare different approaches, including Agile and Waterfall, and practice the varying roles of a Scrum team. This included managing sprints, collecting user stories, and shifting the scope of a project. Combining these skills and collaborative assets helps prepare me to work alongside developers, analysts, and other core members within the Computer Science industry. 

Attempting to translate technical terms towards a non-technical audience is another skill I acquired in CS-250. Through design documentation, sprint reviews, and project presentations, I was able to adopt this core value. In this Capstone, I showcase that skill with my informal code review of my initial artifact. I am able to provide clear explanations that connect technical trade-offs to business impacts. This skill is critical when communicating with stakeholders on risks or designing programs that prevent user errors or crashes.

My previous and current coursework helped me understand the need to review time and space complexity when creating data structures. Weighing the trade-offs between various approaches like linear scans or refactoring flat variables into dictionaries to manage state helped me create programs that avoid performance issues and too many resources. CS-300 (Data Structures and Algorithms: Analysis and Design) helped immensely with this skill set. In that course, I was able to evaluate runtime and memory efficiency using Big O notation. This helped me learn to write code that avoids bottlenecks or resource exhaustion. 

I also adopted skill sets in relational and non-relational architectures. Three specific courses come to mind with these skill sets: DAD-220 (Introduction to Structured Database Environments), CS-340 (Client/Server Development), and CS-465 (Full Stack Development). Through these courses, I’ve been able to perform relational modeling, normalization, and maintain data integrity. I learned to connect Python and JavaScript backends to NoSQL databases and implement CRUD operations, helping me understand how data is interpreted by a program.

I’ve adopted a security mindset, where I approach coding as “the bad guy”, doing my best to spot all instances of weakness. In CS-320 (Software Test, Automation, and Quality Assurance), I learned how to create unit tests, confirm code coverage, and test applications for boundary issues and vulnerabilities. Being able to apply quality assurance and defensive programming techniques like input validation and type enforcement allows me to protect application and data integrity, mitigate harmful injections, and thwart unauthorized access to programs. 

Instead of choosing three unrelated artifacts to showcase my skills, I elected to perform three enhancements to a single artifact: My IT-145 (Foundation in Application Development) Pet Boarding Application. This artifact serves as a visual flowchart rather than a functional program or application. Taking this early project and leading it through three enhancements that each build upon one another shows the full story of my technical growth since starting the Computer Science program. 

The enhancements:
1.	Translate the flowchart into a functional Python program with proper comments and error-handling.
2.	Expand the newly created Python program to include pricing algorithms, dictionary data structures, search capabilities, and collision-handling logic.
3.	Create a full-stack web application using Flask, PyMongo, MongoDB, and HTML. Add pet history for billing purposes along with server-side input validation techniques. 


## **Artifact**
I chose to pursue three enhancements on a single artifact to achieve all required course outcomes. I selected my IT-145 Final Project, which was a Raptor Flowchart representing a visualization of a Pet Boarding Application. The original artifact serves solely as a visual aid to see how an application would function step-by-step. It allows the user to input pet details for intake before presenting a confirmation. It resets after each run. This artifact serves as a solid foundation for all three enhancements to showcase my Computer Science skills and abilities I've acquired thus far. 

Here is a link to the original artifact: [IT-145 Final Program.rap](https://github.com/Archayus97/Archayus97.github.io/blob/main/IT-145%20Final%20Program.rap)

## **Code Review**
I performed a comprehensive code review of my initial artifact and uploaded the video to YouTube. In this review, I provided an in-depth, comprehensive code overview of my initial artifact, its functionality, and various flaws.

<div style="display: flex; justify-content: center;">
  <iframe width="560" height="315"
    src="https://www.youtube.com/embed/duvTCK1bQMQ"
    title="YouTube video player" allowfullscreen>
  </iframe>
</div>

[YouTube Link](https://www.youtube.com/watch?v=duvTCK1bQMQ)

## **Enhancement One**
### **Narrative**
I chose my Pet Boarding Raptor Flowchart application for my first enhancement. It is designed as a visual representation of the flow of a pet boarding program. The artifact does not have any functionality other than the visual representation. I created it in September of 2022 during my IT-145 Foundation in Application Development course. The flowchart allows user input to intake a dog or cat for pet boarding purposes. It asks for the type of pet, name, age, and length of stay as user input. This includes questions for grooming services if the pet type is a dog, and provides a brief confirmation upon accepting the inputs. Once complete, it resets.

I selected this artifact because it serves as a solid foundation for all three enhancements. When reviewing this course, I saw that each enhancement could be built upon one another, meaning I could perform all three enhancements on this single artifact to take it from a visual representation to a fully functioning web application by the third enhancement. I felt that doing so would show my competencies across all course outcomes. Considering this was my first eligible artifact I created over the course of pursuing my degree in Computer Science, it would show how far I’ve come along by turning this into a fully functioning application.

With this initial artifact, it showcases my skills and abilities in user input and output handling, variable initialization, conditional logic, and control flow.  The artifact gives clear prompts to the user when gathering inputs and provides clear confirmation messages after entries, even when there are no available spaces. All variables are initialized prior to use, and boundaries are checked prior to checking in by ensuring the specific pet type has enough available space. 

The first enhancement to my artifact involves translating the flowchart into Python so that the application can function, rather than remain as a visual representation of code. I also included code comments to explain each function and code block, something my initial artifact was lacking. To take it another few steps beyond my initial pseudocode, I imported JSON to have a running database so that the spaces remaining can be saved or reset after exiting the terminal, increasing the program’s usability. With this, I included a reset function to clear the taken spaces from the database. To reduce invalid errors, I removed case sensitivity on inputs, allowing users to type commands or pet types in upper or lower case. I also included error handling for invalid entries on petAge and stayDays using a while-loop to check for integers. Lastly, implemented a while-loop to prevent the terminal from exiting until the user decides to ‘QUIT’. 

This first enhancement achieves the first two course outcomes: 
- "Employ strategies for building collaborative environments that enable diverse audiences to support organizational decision-making in the field of computer science." 
- "Design, develop, and deliver professional-quality oral, written, and visual communications that are coherent, technically sound, and appropriately adapted to specific audiences and contexts."

By translating a program to Python, a widely used programming language, I am reaching more diverse audiences and showing my adaptability to translate logic between the two languages. Raptor is designed as a learning tool, whereas Python is used by many in real-world scenarios. I also built the code so that the script can be imported into existing programs, allowing for external contributions by others. With the added error handling, it allows inexperienced individuals to use the program. For example, a front desk associate at a pet boarding business could easily use the program without worrying about crashing it upon an invalid entry. I added clear and concise comments throughout the code and above each code block. This shows technically sound documentation where others can easily understand the code at first glance. The comments allow even those without coding experience to understand each part of the application and how they function together. 

When converting the flowchart to Python, I learned that a direct translation was more cumbersome than I initially realized. This was the first hurdle I ran into. A direct 1:1 translation of the logic wouldn’t be sufficient as a functioning program. With only IF/ELSE statements, it is extremely lacking. This led me to implement a while-loop to keep the program running after entries. The error-handling I implemented was necessary. When I tested the program, it would crash anytime I entered an invalid entry. After this, I still found it difficult to test the functionality, so I added the JSON database so I could monitor the remaining spaces and test that each decrement was counted and saved. Although I could still refer to my initial pseudocode for the core functions, I had to pivot and create new code for these added features and changes so that the application performs successfully. JSON databases were not my strong suit as well, so I had to refer to my Travlr Project from CS-465 to recall how to implement one properly. Since doing so, I have a better understanding of how I can tackle the next enhancements by expanding the database functionality.

### **Collaboration**
By transitioning and translating my program from Raptor (a purely educational tool to visualize a program) into Python, it allows my code to be accessible to a much broader community of developers, applying to real-world workflows. The program and script are structured in a way that makes them easily importable by larger systems, allowing for external contributions. Since I was able to implement error-handling, those who aren't tech-savvy can run the program easily and safely without worrying about a hard crash. 

### **Professional Communication**
I wrote my code to be clear and concise, with appropriate comments spread throughout the source code. Every code block has its use, which can be easily identified by a comment. This, along with the test case below, allows any team members or those without technical backgrounds to easily understand how each portion of the program functions and interacts with the others. 

### **Enhancement One Test Case**

Within this test case, we can see that the program functions properly within the terminal window. The first test shows a successful dog input with pet name: Test, pet age: 5, number of days: 3, and no grooming. Input error-handling is seen for the dog named "Test3" when I attempt to input an invalid pet type, pet age, and number of days for stay. 

<img width="735" height="794" alt="image" src="https://github.com/user-attachments/assets/cc332a95-839b-42b4-8de0-11cae0981ff6" />


Here is a link to the files contained in my first enhancement: [Enhancement One](https://github.com/Archayus97/Archayus97.github.io/tree/Enhancement-One)


## **Enhancement Two**
### **Narrative**
I chose the same artifact as my first enhancement, the Pet Boarding Raptor Flowchart application. It was designed as a visual representation of the flow of a pet boarding program. It was created in 2022 during my IT-145 Foundation in Application Development course. This artifact collects pet information from user input and provides a confirmation of the pet being checked-in before resetting. This artifact is a solid foundation for all three enhancements in this course. The artifact shows my initial skills with databases and algorithms in sequential execution and initialization, conditional branching, data types, and string concatenation. However, these skills are only tested at the basic level with the initial artifact. Following my first enhancement, I took my recently translated Python application and made an enhancement to the algorithms and data structure aspects of it. 

This current enhancement involves adding a pricing structure, a search function, and a checkout function. For the pricing structure, I expanded my database functionality to include a weight/pet-size structure for dogs. I split the dog spaces into 3 different sizes. Each size will be determined by the user inputting the dog’s weight during the check-in process. Larger sized dogs will have a more expensive daily rate. Error-handling was implemented for typos and incorrect inputs. I added this pricing structure to include the grooming input, where the grooming price will also vary depending on the dog’s size, and is then added to the total price, all of which is implemented in the database. 

Following feedback from my initial code review, I added a search function to allow a user to input a pet name to view its information. By using the search function, the terminal will display all information on the inputted pet name, or it will display all pets in the database if there is no input. Error-handling was implemented to throw a response when there are no matching names. I restructured my JSON database to allow for multiple sizes and refactored from simple integers (available spaces) to a dictionary containing all pet details obtained from inputs. 

To take it another step, I implemented a checkout function. This allows the user to remove a single specific pet from the database, instead of only allowing a full reset. I added error-handling to this function in the event there are no matching pet names, or if there are multiple matching pet names. The application will clarify which specific pet the user is checking out by displaying matching pet names and letting the user select one from the list. I also included error-handling for invalid inputs from the list to throw an error message before continuing the loop.

This enhancement meets the specific course outcome I selected in Module One: 
- "Design and evaluate computing solutions that solve a given problem using algorithmic principles and computer science practices and standards appropriate to its solution, while managing the trade-offs involved in design choices (data structures and algorithms)."
  
By adding weight classes and pricing structures, I improved the application beyond simple sequential execution into multi-branched conditional logic and algorithmic modeling.  Simply having a single rate for all pets is much easier to implement but lacks functionality from a business standpoint. This was the first trade-off I managed. Adding a search function was necessary from a business perspective. Considering the size of information I am working with, ~40 total pets, a linear scan seemed appropriate, allowing for instant execution and results within the terminal. The checkout process implementation shows my experience in handling collisions appropriately. Two pets could have the same name. Rather than assigning each pet an ID, I implemented an interactive prompt for the user to choose the specific pet by displaying their information. This trades away historical billing activity in place of smaller file sizes, quicker application speed, and cleaner database/file information. All three major implementations in this enhancement show my ability to address potential design or logic flaws, solve algorithmic problems, and apply innovative skills for design implementation. 
  
This enhancement was quite the task. I learned to manage trade-offs in my design choices and implement complex algorithmic principles. The first struggle I ran into was modifying my JSON database to expand its functionality. I learned to refactor it into a dictionary, versus keeping it as integers only. When testing the application throughout my modifications, the major issue I ran into was my catSpaces not properly updating. I kept most of my modifications within the DOG pet type but failed to refactor catSpaces as a dictionary. I realized this when the catSpaces would not increase after performing the checkout function. This is because I had initially left it as an integer in my JSON database. When I refactored it as a dictionary, similar to dogSpaces, I was able to properly reflect the correct amount of spaces available after performing the checkout function. The other issue I ran into was failing to properly implement error-handling in my checkout function. I realized towards the end of my modifications that two pets could share the same name, causing issues in the checkout process. I made the design choice of adding an additional interactive input for the user to select a specific pet from the menu if they share the same name. With all of these implementations, I kept the application lightweight and user-friendly. It can still be used by someone with minimal computer and technology experience. 

### **Algorithmic Problem-Solving**
When adding varying rates for dog weight categories and grooming, I expanded beyond sequential execution to multi-branched conditional logic. This allowed my program to quickly calculate various boarding rates based on user input. To help support quick search and checkout functions, I also implemented a linear scan function that immediately produces results within the terminal without unnecessary overhead.

### **Collisions & Trade-offs**
During the checkout process, I had anticipated issues with multiple pets with the same name. To keep the program as concise as possible, I avoided assigning unique IDs to each pet within the database. Instead, I created an interactive menu that is displayed when multiple pets share the same name, allowing the user to pick the correct pet to check out. With this clean and concise JSON structure, I had to trade off historical billing information for a smaller file size, a clean structure, and immediate execution. 

### **Enhancement Two Test Case**
For my second enhancement, I was able to successfully test the search and checkout functions. By adding multiple animals with the same name, we can see that my application will now prompt the user to clarify which specific pet they are looking to check out. The search function can pull all pets at once, or search for a specific pet name to bring up their details.

<img width="644" height="1194" alt="image" src="https://github.com/user-attachments/assets/15d9069d-9135-40c8-a28b-60335bd15d93" />

Here is a link to the files contained in my second enhancement: [Enhancement Two](https://github.com/Archayus97/Archayus97.github.io/tree/Enhancement-Two)


## **Enhancement Three**
### **Narrative**
I chose the same artifact as my first enhancement, the Pet Boarding Raptor Flowchart application. It was designed as a visual representation of the flow of a pet boarding program. It was created in 2022 during my IT-145 Foundation in Application Development course. This artifact collects pet information from user input and provides a confirmation of the pet being checked-in before resetting. This artifact is a solid foundation for all three enhancements in this course, serving as a baseline visualization of application flow. The artifact shows my initial software development skills with program design, data collection, and decision branching. However, these skills are only tested at the basic level with the initial artifact. After finishing my second enhancement, which involved adding pricing structures, a search function, and a checkout function, I made an enhancement to the database aspect of my application. 

This final enhancement involved creating a MongoDB interface via HTML to have a functioning webpage to showcase my application. I used Flask and PyMongo when creating the webpage. I implemented all existing functions from my second enhancement to keep a level of consistency across the transition to HTML. Following feedback from my second enhancement, I added a history table to show pets that were previously checked out. This makes it easier to track pet history for billing purposes. Instead of being saved to a .JSON file, all pet data is now saved through MongoDB. I decided to keep a single-document architecture for all information to keep the program concise, considering there’s only a maximum of 42 pets total that can be added to the database. Within my newly added index.html file, I structured the webpage to contain separate sections for the available spaces, the intake form (where the user inputs pet information to check-in), a table for checked-in pets, and a pet history table for billing purposes. I also added a free-use logo (attribution listed in the footer and README file) above my application header to make it feel like an official webpage.

I met the following course outcomes with this final enhancement:
- "Demonstrate an ability to use well-founded and innovative techniques, skills, and tools in computing practices for the purpose of implementing computer solutions that deliver value and accomplish industry-specific goals (software engineering/design/database)”
- "Develop a security mindset that anticipates adversarial exploits in software architecture and designs to expose potential vulnerabilities, mitigate design flaws, and ensure privacy and enhanced security of data and resources”

By integrating a Python and Flask backend using PyMongo and MongoDB and pairing it all with an HTML frontend, I showcased my skills in full-stack development. This application now mirrors a real-world boarding application workflow, showcasing my design skills. Pets are now categorized and housed within the database and coupled with the fees involved. These additions, along with the history table, showcase that I can accomplish industry-specific goals. 

I implemented server-side input validation to enhance the security aspect of the application. Whitespace is stripped from pet names to prevent any issues with searching for the right pet to check-out from the active list. I also added forced values for pet age, weight, and stay days to prevent missing or negative values, which would lead to billing issues if allowed. I had Flask bound to the local machine the application is running on to prevent outside access and manipulation. I don’t believe I need any more changes across this enhancement and previous enhancements to meet the course outcomes, as all three enhancements cover all five outcomes together. 

This was the most difficult enhancement as my initial skills in HTML and Flask were lacking. I did have previous experience working with them, but that was restricted to adjusting existing code in past projects versus creating my own code from scratch. I consulted with various HTML and Flask glossaries/dictionaries to recall each element I needed to create this application. Attempting to create the proper look and feel of the application within my HTML index took many attempts. This involved adjusting the font size, border visibility, centering, and I struggled with creating the history table as well. Upon initial implementation, it brought many syntax errors with it as I failed to call for the history table both checkin & checkout properly. Upon throwing the error, it took quite some time to find these two simple mistakes, since it was throwing the errors to a different section of my code (load_data). However, I was able to squash all errors and create a fully functioning application within a webpage that is lightweight, user-friendly, and visually appealing. One of my initial goals is still met: the application can still be used by someone with minimal computer and technology experience. 

### **Technical Innovation & MongoDB Operations**
I redesigned the application into a  full-stack web application by pairing Python, Flask, and PyMongo on the backend. On the frontend interface, I created a structured HTML interface tied to a MongoDB database. By converting over the checkout function to a history table, I transformed the original application from a basic check-in/check-out tool into a relevant billing and record-keeping system. All these changes were made while keeping the interface structured and user-friendly. I was able to keep my original goal of designing the program to be used by anyone, including those without technical experience. When replacing the JSON file from previous enhancements with MongoDB via PyMongo, I was able to handle state management and CRUD operations throughout the application. When checking in a pet, Flask confirms the data and appends the pet dictionary to the pets array. Once appended, the dog or cat spaces get decremented to ensure space availability is updated in real time. After each input, the "replace_one()" function updates the nested arrays and available spaces. This same function also creates the initial database if one has not been created yet. I use the "find_one()" function to retrieve current available space, checked-in pets, and billing history. I then use my template within index.html to visibly show them within the application. When checking out a pet, I used the "pop()" function to remove the pet from the active list, while also using the "insert()" function to store its information within the pet history section. 

### **Security Practices**
By adopting an adversarial mindset, I implemented server-side input validation to help ensure data integrity and to prevent billing manipulation. I attempted and succeeded at breaking my application multiple times through input testing, allowing me to discover as many potential avenues for errors as I could. I stripped whitespace from inputs on the backend to prevent issues with the search function and forced numerical values on any integer input. I also bound Flask to the local machine to prevent unauthorized outside access. If I were to create and deploy this application for a legitimate business with multiple authorized devices being able to access the application, I would expand the protection further. This could include features like user authentication and role-based access for staff, HTTPS encryption for any data being added, query protections against NoSQL injection, or even automated routine backups of the database at set intervals. 

### **Enhancement Three Test Case**

I created a video showcasing the full functionality of the final enhancement to the initial program. In this video, we can see that the input error-handling is successful, as the check-in process cannot be completed without valid inputs. By utilizing an interactive table for checked-in pets and pet history, it greatly reduces the chances of mistakenly checking out the incorrect pet. 

<div style="display: flex; justify-content: center;">
  <iframe width="315" height="560"
    src="https://www.youtube.com/embed/vCwagWAjJZc"
    title="Short player" allowfullscreen>
  </iframe>
</div>

[YouTube Link](https://www.youtube.com/shorts/vCwagWAjJZc)

Here is a link to the files contained in my final enhancement: [Enhancement Three](https://github.com/Archayus97/Archayus97.github.io/tree/Enhancement-Three)
