from textnode import *
from htmlnode import *
from markdown_blocks import *
import os
import shutil
import datetime
import sys

def clear_public(pub):
    # Check if the ./public directory exists and delete everything in it:
    if os.path.exists(pub):
        # Get a list of files and directories in the ./public directory to be able to delete them:
        print(f"Current contents of the {pub} directory:")
        files = os.listdir(pub)
        print(files)
        for file in files:
            if os.path.isdir(f"{pub}/{file}"):
                shutil.rmtree(f"{pub}/{file}")
            else:
                os.remove(f"{pub}/{file}")
    # If it doesn't exist, create it
    else: 
        # print(f"{pub} didn't exist, creating...")
        os.mkdir(pub)
    return

def file_copy(path, sub = ""):
    if sub == "":
        pub_path = "./docs"
    else:
        pub_path = "./docs" + "/" + sub
    if sub == "":
        stat_path = path
    else:
        stat_path = path + "/" + sub
    
    # Get a list of files in the "path" directory to copy over to the ./public directory:                
    path_files = os.listdir(stat_path)
    for file in path_files:
        # If it is a directory, recursively call the function with the path of the directory:
        if os.path.isdir(f"{stat_path}/{file}"):
            # print(f"This is a directory, recursing on {stat_path}/{file}:")
            # print(f"Creating directory {pub_path}/{file}...")
            pub_path2 = f'{pub_path}/{file}'
            os.mkdir(pub_path2)
            file_copy(stat_path, file)
        else:   
            # print(f"Copying {stat_path}/{file} to {pub_path}")
            shutil.copy(f"{stat_path}/{file}", pub_path)

def generate_page(from_path, template_path, dest_path, basepath):
    print(f"\nGenerating page from {from_path} to {dest_path} using {template_path}\n")
    with open(from_path) as input:
        md = input.read()    
        input.close()
    templ = open(template_path).read()
    # print("use markdown_to_html_node function and .to_html method to convert the MD file to an HTML string")
    node = markdown_to_html_node(md)
    html = node.to_html()
    # print( )
    # print(html)
    title = extract_title(md)
    # print(f"\nExtracted title is '{title}'\n")
    templ = templ.replace("{{ Title }}", title)
    templ = templ.replace("{{ Content }}", html)
    templ = templ.replace('href="/', 'href="' + basepath)
    templ = templ.replace('src="/', 'src="' + basepath)
    # print(templ)
    if os.path.exists(dest_path) == False:
        pass
        # print("Creating a new index.html file...")
    with open(dest_path,'w') as output:
        output.write(templ)

    
      
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    dir_list = os.listdir(dir_path_content)
    cont_path = dir_path_content
    dest_path = dest_dir_path
    for name in dir_list:
        # print(f"testing for {name}...")
        if os.path.isdir(os.path.join(cont_path, name)):
            # print(f"{name} is a directory.")
            # print(f"Creating directory {name}...")
            os.mkdir(os.path.join(dest_dir_path, name))
            # print("Recursively calling...")
            generate_pages_recursive(os.path.join(dir_path_content, name), template_path, os.path.join(dest_dir_path, name), basepath)
        else:
            # print(f"{name} is a file")
            # print(f"Creating new index file in folder {dir_path_content}")
            generate_page(os.path.join(cont_path, name), template_path, os.path.join(dest_path, "index.html"), basepath)



def main():
    dir_path_static = "./static"
    dir_path_content = "./content"
    template_path = "./template.html"
    default_basepath = "/"
    basepath = default_basepath
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    pub = './docs'
    clear_public(pub)

    print("These are the new contents of ./public, and should be empty:")
    print(os.listdir(pub))
    
    file_copy(dir_path_static)

    # html = generate_page("./content/index.md", "template.html", "./public/index.html")
    # print(html)

    html = generate_pages_recursive(dir_path_content, template_path, pub, basepath)

    print("...")
    now = datetime.datetime.now()
    print(now)


main()
