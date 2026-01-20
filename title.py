# <div id="first" class="desire">
#                         <h1>자아<br>실현 욕구</h1>
#                     <a href ="#first_content">
#                     </a>
#                 </div>
#                 <div id="second" class="desire">
#                     <a href ="#second_content">
#                         <h1>존경 욕구</h1>
#                     </a>
#                 </div>
                    
#                 <div id="third" class="desire">
#                     <a href ="#third_content">
#                         <h1>소속감와 애정욕구</h1>
#                     </a>
#                 </div>
#                 <div id="fourth" class="desire">
#                     <a href = "#fourth_content">
#                         <h1>안전 욕구</h1>
#                     </a>
#                 </div>
                    
#                 <div id="fifth" class="desire">
#                     <a href = "#fifth_content">
#                         <h1>생리적 욕구</h1>
#                     </a>

id = ["first", "second", "thrid", "fourth", "fifth"]
    
    
def h1_maker(content, link):
    
    for i in range(len(id)):
        rep = id[i]
        
        title = f"""
        <div id={content}>
            <a hrf = "[link]"
                <h1>[content]</h1>
            </a>
        </div>
        """
    
        
    title.replace("[content]", content).replace("[link]", link)
    
    