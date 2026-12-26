
# Creating Two strings Containing extra Whitespaces,inconsistency  
name = "   mOsEs aChIlOkO   "
course = "  ** LEARNING PYTHON **   "

# Printing the original strings
print("==== This is the Original String====")
print("Original name:", name)
print("Original course:", course)

# Cleaning the strings with Strip, Title and LowerCas
clean_name = name.strip().title()
clean_course = course.strip().lower()

# Using the .replace() 
clean_course = clean_course.replace("**", "")

# Printing cleaned strings
print("==== This is the Cleaned Strings====")
print("Cleaned name:", clean_name)
print("Cleaned course:", clean_course)

