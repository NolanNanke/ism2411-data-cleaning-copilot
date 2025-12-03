#What Copilot Generated
When I was writing my script, I used Copilot to help me with a couple of the functions. I basically typed out comments like "load data from CSV" or "clean column names" and Copilot filled in the code for me. It gave me a
'load_data' function with 'pd. read_csv' and also a function that cleaned up column names. That was super helpful because I didn't have to start from scratch.
#What I Modified
I didn't just accept Copilot's code as it was. For example, the column cleaning function only replaced spaces, but I added •
"str.strip()' and '.str.lower()' so the names were more consistent. Copilot also suggested filling missing
values with zeros, but I thought dropping rows made more sense for this dataset, so I changed that. I also had to fix some typos (like "clean_column_dames" instead of "clean_column_names") and make sure the variable names matched what I was actually using.
#What I Learned
I learned that cleaning data in Python is more than just running a few commands, you have to think about what makes sense for the specific dataset. For example, I had to convert the price and quantity columns to numbers before I could filter out negatives, otherwise Python gave me errors. I also learned that Copilot is good at giving me a starting point, but it doesn't know the details of my data. I had to check the column names myself and adjust the code.
#Overall Takeaway
Using Copilot felt so much faster than doing it by your self because it throws out ideas fast, but even though I still had to double check everything. It saved me time on writing basic functions, but I had to make changes so the code actually worked with my dataset. Overall, I feel more confident now about using Copilot responsibly and about cleaning up messy data with pandas.