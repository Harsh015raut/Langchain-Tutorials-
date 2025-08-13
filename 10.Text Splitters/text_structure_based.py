from langchain.text_splitter import RecursiveCharacterTextSplitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap = 0
)
text = """
GitHub is a platform that hosts Git repositories, which are used by developers and programmers to work together on source code. It allows software engineers and developers to manage projects, share progress, and collaborate on open-source projects.
 GitHub is a cloud-based Git hosting provider, offering features such as enterprise support, team collaboration, and security posture.
 It is a place where software developers store their code so they can have a backup and share it with other developers.
 Additionally, GitHub is a for-profit company that offers a cloud-based Git repository hosting service, making it easier for individuals and teams to use Git for version control and collaboration.
"""
chunks = splitter.split_text(text)
print("Total no. of chunks obtained: ",len(chunks))
print(chunks)