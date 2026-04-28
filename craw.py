import requests
from bs4 import BeautifulSoup

b_url = 'https://www.biquluo.info'

def fetch_url(url):
    # 发送HTTP请求获取网页内容
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Failed to retrieve the webpage. Status code: {response.status_code}")
        return []

    # 解析网页内容
    soup = BeautifulSoup(response.content, 'html.parser')
    return soup

def fetch_a_tags_href_from_dl(soup):
    # 查找所有的<dl>标签
    dl_tags = soup.find_all('dl')
    href_links = []
    
    for dl in dl_tags:
        # 在每个<dl>标签中查找所有的<a>标签
        a_tags = dl.find_all('a')
        for a in a_tags:
            href = a.get('href')
            
            # 获取每个<a>标签的文本内容
            text = a.get_text(strip=True)
            
            if '更' in text:
                #print(text)
                continue
            if '回归通' in text:
                #print(text)
                continue
            if '浮生' in text:
               # print(text)
                continue
            if '请假' in text:
               # print(text)
                continue
            
            print(text)
            
            if href:
                href_links.append(b_url + href)
                
    href_links = href_links[12:]
    
    return href_links

def fetch_h1_content(soup):  
    # 查找所有的<h1>标签
    h1_tags = soup.find_all('h1')
    
    # 提取每个<h1>标签的文本内容
    h1_contents = [tag.get_text(strip=True) for tag in h1_tags]
    
    if h1_contents:
        print("Contents inside <h1> tags:")
        for content in h1_contents:
            print(content)
            return content
    else:
        print("No <h1> tags found on the page.")

def fetch_content_from_div(soup):
    div_id = 'content'
    
    # 查找指定id的div标签
    div_tag = soup.find('div', {'id': div_id})
    if not div_tag:
        print(f"No <div> tag found with id '{div_id}'")
        return None
    
    # 移除所有<p>标签及其内容
    for p in div_tag.find_all('p'):
        p.decompose()
    
    # 移除所有<b>标签及其内容
    for p in div_tag.find_all('b'):
        p.decompose()
        
    # 移除所有<a>标签及其内容
    #for p in div_tag.find_all('a'):
     #   p.decompose()
        
    # 移除特定标签及其内容
    for d in div_tag.find('div', {'id': 'center_tip'}):
        d.decompose()
    
    # 移除特定标签及其内容
    for d in div_tag.find('div', {'align': 'center'}):
        d.decompose()
    
    # 返回div标签内的文本内容
    content = div_tag.get_text(strip=True)
    if content:
        print(f"{content}")
    else:
        print("No content found.")
        
    # 去掉特定字符串
    remove_string = '章节错误,点此报送(免注册)'
    content = content.replace(remove_string, '').strip()
    print(f"{content}")
    
    return content

def append_to_txt_file(content, file_path):
    try:
        with open(file_path, 'a', encoding='utf-8') as file:
            file.write(content + '\n')
        print(f"Content appended to {file_path}")
    except Exception as e:
        print(f"An error occurred while appending to the file: {e}")
        

# 写入文件
file_path = 'D:\\工作学习\\不老酒之千年日记.txt'
def write_url_to_txt(link):
    #url = 'https://www.biquluo.info/2/2268/1358448.html'  # 替换为你要抓取的网页URL
    soup = fetch_url(link)
    h1_contents = fetch_h1_content(soup)
    content = fetch_content_from_div(soup)


    append_to_txt_file(h1_contents, file_path)
    append_to_txt_file(content, file_path)
    
# 示例用法
url = b_url + '/2/2268/'
soup = fetch_url(url)
links = fetch_a_tags_href_from_dl(soup)

for link in links:
    print(link)
    write_url_to_txt(link)
    

