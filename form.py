from kivymd.app import MDApp
from kivy.lang import Builder
import mysql.connector as conn
from datetime import datetime
from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDFlatButton, MDRaisedButton , MDIconButton
from kivymd.uix.gridlayout import MDGridLayout 
from kivymd.uix.textfield import MDTextField
#local module
from download_pdf.download import download_file


import os
import re
#local module
from store_file.store_file import store




db = conn.connect(host="localhost" , user="root" , password="Your Password" , database="formApp")
cursor = db.cursor()
db.autocommit = True

class FormApp(MDApp):
    def build(self):
        kivy = Builder.load_file("design.kv")
        return kivy
    
    def on_start(self):
        self.user_ac_btn = self.root.ids.user_ac_btn
        self.admin_ac_btn = self.root.ids.admin_ac_btn

        
        
        self.org_ip = self.root.ids.organization
        self.create = self.root.ids.create_ac
        
        self.username = self.root.ids.username.text
        self.password = self.root.ids.password.text
        self.username_box = self.root.ids.username
        self.password_box = self.root.ids.password
        self.error = self.root.ids.c_error_msg
        
        self.l_error_box = self.root.ids.error
        self.l_error_msg = self.root.ids.error_msg
        
        self.left_grid_user = self.root.ids.left_grid_user
        self.right_grid_user = self.root.ids.right_grid_user
        
        #creating new ac
        
        
        self.org_name = self.org_ip.text
        self.error_box = self.root.ids.c_error
        self.org_ip.height = "0dp"
        self.org_ip.size_hint_y = 0
        self.admin_head = self.root.ids.org_name_heading
        
        
        
        if os.path.exists("logged.txt"):
            
            with open("logged.txt" , "r") as log : 
                type = log.readlines()
            
            if(len(type) == 2):
                self.root.current = "user_dashboard"
                
                
                admin_name = "Tanmay"     # Custom Form Display to User.
                organization_name = "sanjivni hospital"
                
                
                cursor.execute(f"select * from {self.make_table_name(admin_name, organization_name)}")   #Custoom Form Display to User.
                for data in cursor.fetchall():
                    if(self.left_grid_user.rows+1 == self.right_grid_user.rows or self.left_grid_user.rows == self.right_grid_user.rows):
                        self.add_form_card(organization_name, data[2], self.left_grid_user)
                        self.left_grid_user.rows += 1
                                                                
                    else:
                        self.add_form_card(organization_name, data[2], self.right_grid_user)
                        self.right_grid_user.rows += 1  
                
                
            elif(len(type) == 3):
                self.root.current = "admin_dashboard"
                self.admin_head.text = type[2]
                self.hospital_name = type[2]
                self.left_grid = self.root.ids.left_grid
                self.right_grid = self.root.ids.right_grid
                count = 0        
                cursor.execute(f"select * from {self.make_table_name(type[0] , type[2])}")
                for form in cursor.fetchall():
                    
                    count+=1 
                    if(self.left_grid.rows+1 == self.right_grid.rows or self.left_grid.rows == self.right_grid.rows):
                        self.add_form_card(type[2], form[2], self.left_grid)
                        self.left_grid.rows += 1
        
                    else:
                        self.add_form_card(type[2], form[2], self.right_grid)
                        self.right_grid.rows += 1
                        
                if(count >= 12):
                    self.add_form_btn = self.root.ids.frm_add_btn
                    self.add_form_btn.disabled = True
                    
                    
        
        
    def select_user_ac(self):
        
        
        self.user_ac_btn.md_bg_color = (0.120, 0.125, 0.130, 1)
        self.user_ac_btn.text_color = (1,1,1,1)
        self.admin_ac_btn.md_bg_color = (0,0,0,0)
        self.admin_ac_btn.text_color = (0,0,0,1)
        self.org_ip.hint_text_color_normal = (1,1,1,0)
        self.org_ip.size_hint_y = 0
        self.org_ip.height = "0dp"
        self.create.text = "Create My Account As User."
        
    def select_user_login(self):
        
        self.user_log_btn = self.root.ids.user_log_btn
        self.admin_log_btn = self.root.ids.admin_log_btn
        self.log_org_ip = self.root.ids.log_org_ip
            
        self.user_log_btn.md_bg_color = (0.120, 0.125, 0.130, 1)
        self.user_log_btn.text_color = (1,1,1,1)
        self.admin_log_btn.md_bg_color = (0,0,0,0)
        self.admin_log_btn.text_color = (0,0,0,1)
        self.log_org_ip.hint_text_color_normal = (1,1,1,0)
        self.log_org_ip.size_hint_y = 0
        self.log_org_ip.opacity = 0
        self.log_org_ip.height = "0dp"
        self.log_org_ip.hint_text_color = (0,0,0,0)
        self.username_box.text = ""
        self.password_box.text = ""
        
    def select_admin_login(self):
            
        self.user_log_btn = self.root.ids.user_log_btn
        self.admin_log_btn = self.root.ids.admin_log_btn
        self.log_org_ip = self.root.ids.log_org_ip
                
        self.user_log_btn.md_bg_color = (0,0,0,0)
        self.user_log_btn.text_color = (0,0,0,1)
        self.admin_log_btn.md_bg_color = (0.120, 0.125, 0.130, 1)
        self.admin_log_btn.text_color = (1,1,1,1)
        self.log_org_ip.hint_text_color_normal = (1,1,1,1)
        self.log_org_ip.size_hint_y = None
        self.log_org_ip.opacity = 1
        self.log_org_ip.height = "60dp"
        self.log_org_ip.hint_text_color = (1,1,1,1)
        self.username_box.text = ""
        self.password_box.text = ""
        self.log_org_ip.text = ""
        
        
    def select_admin_ac(self):
        
            
        
        self.admin_ac_btn.md_bg_color = (0.120, 0.125, 0.130, 1)
        self.admin_ac_btn.text_color = (1,1,1,1)
        self.user_ac_btn.md_bg_color = (1,1,1,0)
        self.user_ac_btn.text_color = (0,0,0,1)
        self.org_ip.hint_text_color_normal = (1,1,1,1)
        self.org_ip.size_hint_y = None
        self.org_ip.height = "60dp"
        self.create.text = "Create My Account As Admin."
        
    def user_login_check(self):
        self.username = self.root.ids.username.text
        self.password = self.root.ids.password.text
        self.org_name = self.org_ip.text
        self.log_org_ip = self.root.ids.log_org_ip
        self.admin_head = self.root.ids.org_name_heading
        
        self.user_log = False
        self.user_log_select = False
        self.admin_log = False
        cursor.execute("select * from formApp.user_login")
        for user in cursor.fetchall():
            if(self.username == user[0] and self.password == user[1]):
                self.user_log = True
                print("User Found !!!!")
                self.l_error_box.opacity = 1
                self.l_error_msg.text = "User Login Successful."
                
                self.root.current = "user_dashboard"
                with open("logged.txt" , "w") as u:
                    u.write(f"{self.username}\n{self.password}")
                break
            
        if(self.user_log == False):
            cursor.execute("select * from formApp.admin_login")
            for admin in cursor.fetchall():
                if(self.username == admin[0] and self.password == admin[1] and self.log_org_ip.text == admin[3]):
                    self.admin_log = True
                    print("Admin Found !!!!")
                    self.l_error_box.opacity = 1
                    self.l_error_msg.text = "Admin Login Successful."
                    self.root.current = "admin_dashboard"
                    
                    with open("logged.txt" , "w") as a:
                        a.write(f"{self.username}\n{self.password}\n{self.log_org_ip.text}")
                        
                    self.admin_head.text = self.log_org_ip.text
                    break
        
        else:
            pass
             
        if(self.user_log == False  and   self.admin_log == False):
            self.l_error_box.opacity = 1
            self.l_error_msg.text = "Incorrect credentials."
            
                
    
            
    def create_user(self):
        self.u_name = self.root.ids.u_name.text
        self.passw = self.root.ids.passw.text
        self.c_pass = self.root.ids.c_pass.text
        self.error = self.root.ids.c_error_msg
        self.org_name = self.org_ip.text
        user = self.u_name.replace(" " , "_")
            
        date = datetime.now().strftime("%d-%m-%Y")
        if(self.org_ip.size_hint_y == 0):
            if(self.passw == self.c_pass and self.passw != "" and self.c_pass != ""):
                cursor.execute("select * from formApp.user_login")
                user_name_exisit = False
                for names in cursor.fetchall():
                    if(names[0] == self.u_name):
                        user_name_exisit = True
                
                if(not user_name_exisit):
                    cursor.execute("insert into user_login(username , pass , date) values(%s,%s,%s)" , (str(self.u_name),str(self.passw),date))
                    cursor.execute(f"create table user_{user}(organization_name varchar(30) , form varchar(30))")
                    self.error_box.opacity = 1
                    self.error.text = "Account Created Successfully"
                    self.error.text_color = (0,1,0,1)
                    
                else:
                    self.error_box.opacity = 1
                    self.error.text_color = (1,0,0,1)
                    self.error.text = "Username Already Exist."
                    
            elif(self.passw == "" or self.u_name == "" or self.c_pass == ""):
                self.error_box.opacity = 1
                self.error.text_color = (1,0,0,1)
                self.error.text = "Enter Information First."
                
            else : 
                self.error_box.opacity = 1
                self.error.text = "Password Not Matching...."
        
        
        
        # Admin ac creation   (it is not working)
                   
        else:
            check_pass = False
            if(self.passw == self.c_pass and self.passw != None and self.c_pass != None):
                check_pass = True
                
            else : 
                pass
            
            if(check_pass):
                if(self.check_org(self.org_name)):
                    
                    cursor.execute("select * from admin_login")
                    admin_name_exist = False
                    
                    for admins in cursor.fetchall():
                        if(self.u_name.lower() == str(admins).lower()):
                            admin_name_exist = True
                            
                    if(not admin_name_exist):
                        table_name = self.make_table_name(self.u_name, self.org_name)
                        cursor.executemany("insert into admin_login(username , pass , date , organization) values(%s,%s,%s,%s)" , [(self.u_name,self.passw,date,self.org_name)])
                        cursor.execute(f"create table {table_name}(file_name varchar(255) , file_data longblob , form_title varchar(30))")
                        self.error_box.opacity = 1
                        self.error.text = "Organization Account Created Successfully"
                        self.error.text_color = (0,1,0,1)
                        
                    else:
                        self.error_box.opacity = 1
                        self.error.text_color = (1,0,0,1)
                        self.error.text = "Username Already Exist !!"
                    
                else : 
                    self.error_box.opacity = 1
                    self.error.text_color = (1,0,0,1)
                    self.error.text = "Organization not found !!"
                    
            elif(self.passw == "" or self.u_name == "" or self.c_pass == ""):
                self.error_box.opacity = 1
                self.error.text_color = (1,0,0,1)
                self.error.text = "Enter Information First."
                
            
    
    def check_org(self,name):
        cursor.execute("select * from formApp.org_names")
        for org in cursor.fetchall():
            if(name == org[0]):
                return True
            
        return False
    
    def select_template(self):
        self.form_title = self.root.ids.form_title.text
        self.form_error = self.root.ids.form_error_text
        self.form_error_card = self.root.ids.form_error_box
        self.upload_form = False
        with open("logged.txt" , "r") as file:
            data = file.readlines()
            
        data_stored = store(self.make_table_name(data[0], data[2]) , self.form_title)
        
        if(data_stored):
            self.form_error_card.opacity = 1
            self.form_error.text = "template stored successfully."
            self.upload_form = True
            
        
    def form_upload(self):
        if(self.upload_form):
            self.form_error_card.opacity = 1
            self.form_error.text = "Form Uploaded"
            
        else :
            self.form_error_card.opacity = 1
            self.form_error.text = "Upload Template File First."
            
        
            
    # def display_forms(self,org):
    #     with open("logged.txt","r") as f:
    #         name = f.readlines()
    #     query = f"select * from admin_{name[0]}_"
    
    
    
    def make_table_name(self , username, organization):
        username = username.strip()
        organization = organization.strip()

        username = re.sub(r'[^a-zA-Z0-9_]', '_', username)
        organization = re.sub(r'[^a-zA-Z0-9_]', '_', organization)

        return f"admin_{username}_{organization}"


    def add_form_card(self, form_title, file_name , container):
        
        
        card = MDCard(
            orientation="vertical",
            size_hint_y=None,
            size_hint_x=0.7,
            
            pos_hint={"center_x": 0.5,"center_y": 0.2},
            
            height="100dp",
            elevation=0.2,
            md_bg_color=(0.9, 1, 0.9, 1)
        )
        
        
        
        main = MDGridLayout(
                        cols=1,
                        rows=2
                    )
        
        
        
        

        main.add_widget(
            MDLabel(
                text=form_title,
                bold=True,
                adaptive_height=True,
                halign="center"
            )
        )
        info = MDGridLayout(
            cols=2,
            rows=1
        )
        
        

        info.add_widget(
            MDLabel(
                text=file_name,
                adaptive_height=True,
                halign="center"
            )
        )
        
        info.add_widget(
            MDIconButton(
                icon="arrow-right",
                line_color=(0, 0, 0, 1),
                halign="center",
                size_hint_x=None,
                width="30dp",
                pos_hint={"center_x": 0, "center_y": 0.5},
                on_release=lambda x: self.display_form(form_title,file_name))
        )
        
        main.add_widget(
               info     
                )

        card.add_widget(main)
        container.add_widget(card)
        
    def display_form(self, form_title , file_name):
        organization = form_title
        f_title = file_name
        self.form_title = form_title
        self.file_name = file_name  
        self.root.transition.direction = "left"
        self.root.current = "form_display"
        title = self.root.ids.form_title_display
        
        
        
        self.ip_layout = self.root.ids.user_info_grid
        title.text = file_name
        users = []
        cursor.execute("select username from admin_login where organization = %s",(form_title,))
        
        for user in cursor.fetchall():
            users.append(user[0])
        
        for items in users:
            table_name = self.make_table_name(items,organization)
            cursor.execute(f"select file_data from {table_name} where form_title=%s" , (f_title,))
            result = cursor.fetchone()
            
            if(result is not None):
                with open(f"{organization}_{file_name}.txt" , "wb") as f_template:
                    f_template.write(result[0])
                
                break
            
            
        
            
        
        self.hint_list = []
         # change
             
        with open(f"{organization}_{file_name}.txt" , "r") as template_lines:
            lines = template_lines.readlines()
            
        for line in lines:
            if("[" in line):
                start = line.find("[")+1
                end = line.find("]")    
                self.hint_list.append(line[start:end])
                
        
        self.clear_all(self.ip_layout)
                
        for hint_line in self.hint_list :
            
            self.insert_ip(self.ip_layout,hint_line,organization,file_name)
            
        with open("logged.txt" , "r") as login_type:
            login = login_type.readlines()
            
        if(len(login) == 3):
            self.delete = self.root.ids.delete_btn
            
            self.delete.disabled = False
            self.delete.opacity = 1
            
            self.delete.bind(on_release=lambda instance: self.delete_form(file_name))
            
        
            
        if(len(login) == 2):
            u_table = f"user_{login[0].replace(" " , "_")}"
            form_exist = False
            cursor.execute(f"select * from {u_table.lower()}")
            for form in cursor.fetchall():
                if(form_title == form[0] and file_name == form[1]):
                    form_exist = True
                    
            if(not form_exist):
                cursor.execute(f"insert into {u_table.lower()}(organization_name , form) values(%s,%s)" , (form_title , file_name))
            
            
        self.args = (form_title , file_name)
        print(self.hint_list)
        
        
    def insert_ip(self,layout,hint,organization,file_name):
        
        layout.add_widget(
            MDTextField(
                hint_text = hint,
                line_color_normal = (0,0,0,0.9),
                mode = "rectangle",
                pos_hint = {"center_x":0.5},
                font_name = "NotoSansDevanagari.ttf",
                size_hint_y=0.5,
                on_text_validate = lambda x : self.insert_info(organization,file_name,hint,x.text)
            )
        )
        layout.rows += 1
    
    def insert_info(self , organization , file_name , temp , replace ):
        
        self.form_preview = self.root.ids.form_preview   
        with open(f"{organization}_{file_name}.txt" , "r") as read_file:
            form = read_file.readlines()
                    
        info = {temp : replace}
        for phrase in form:
            if("[" in phrase):
                start_p = phrase.find("[")+1
                end_p = phrase.find("]")
                if(temp.lower() == phrase[start_p:end_p].lower()):
                    
                    start = phrase.find("[")
                    end = phrase.find("]")+1
                    
                    
                    patient_info = phrase.replace(phrase[start:end] , info[temp])
                    
                    index = form.index(phrase)
                    form[index] = patient_info

                
        
        
                    
        with open(f"{organization}_{file_name}.txt","w") as empty :
            empty.write("")   
              
        for line in form:
            with open(f"{organization}_{file_name}.txt" , "a") as user:
                user.write(f"{line}")
                        
        with open(f"{organization}_{file_name}.txt" , "rb") as binary:
            binary_info = binary.read()
            
        with open(f"{organization}_{file_name}.pdf" , "wb") as binary_pdf:
            binary_pdf.write(binary_info)
            
        
        with open(f"{organization}_{file_name}.pdf" , "rb") as f_pdf:
            f_data = f_pdf.read()
         
        with open("preview_form.txt" , "wb") as p1:
            p1.write(f_data)
            
        with open("preview_form.txt" , "r") as p2:
            p_form_data = p2.read()
        
        self.form_preview.text = p_form_data
        
        os.remove(f"{organization}_{file_name}.pdf")
                   
        
    def go_home(self):
        with open("logged.txt" , "r") as home:
            list = home.readlines()
                
        if(len(list) == 2):
            
            self.root.current = "user_dashboard"
                
        elif(len(list) == 3):
            self.root.current = "admin_dashboard"
        
    def display_form_user(self):
        self.left_grid_user = self.root.ids.left_grid_user
        self.right_grid_user = self.root.ids.right_grid_user
        self.search_org = self.root.ids.search_org.text
        search = []
        
        is_org = False
        
        all_admins = []
        all_org = []
        cursor.execute("select * from formApp.admin_login")
        org = self.search_org.strip().lower()
        for admin in cursor.fetchall():
            
            if( org == admin[3].lower()):
                search.append(admin[0])
                is_org = True
            
            all_admins.append(admin[0])
            all_org.append(admin[3])

                
        
                
        if(org == ""):
            cursor.execute(f"select * from formApp.{self.make_table_name("Tanmay","sanjivni hospital")}")   #Custom Form Display to User.
            for data in cursor.fetchall():
                if(self.left_grid_user.rows+1 == self.right_grid_user.rows or self.left_grid_user.rows == self.right_grid_user.rows):
                    self.add_form_card("sanjivni hospital", data[2], self.left_grid_user)
                    self.left_grid_user.rows += 1
                                                                            
                else:
                    self.add_form_card("sanjivni hospital", data[2], self.right_grid_user)
                    self.right_grid_user.rows += 1  
                
        
                
                
          
        else :
            if(is_org):
                for item in search:
                    table = self.make_table_name(item , org)
                    cursor.execute(f"select * from formApp.{table}")
                    for data in cursor.fetchall():
                        if(self.left_grid_user.rows+1 == self.right_grid_user.rows or self.left_grid_user.rows == self.right_grid_user.rows):
                            self.add_form_card(org, data[2], self.left_grid_user)
                            self.left_grid_user.rows += 1
                                                                
                        else:
                            self.add_form_card(org, data[2], self.right_grid_user)
                            self.right_grid_user.rows += 1  
                            
            else:
                
                if(len(all_admins) == len(all_org)):
                    for i in range(len(all_admins)):
                        admin_table = self.make_table_name(all_admins[i], all_org[i])
                        cursor.execute(f"select * from {admin_table}")
                        
                        for forms in cursor.fetchall():
                            if(org.lower() in forms[2].lower()):
                                if(self.left_grid_user.rows+1 == self.right_grid_user.rows or self.left_grid_user.rows == self.right_grid_user.rows):
                                    self.add_form_card(all_org[i], forms[2], self.left_grid_user)
                                    self.left_grid_user.rows += 1
                                                                                                
                                else:
                                    self.add_form_card(all_org[i], forms[2], self.right_grid_user)
                                    self.right_grid_user.rows += 1 
                                        
        
        
        
    def clear_all(self,widget):
        widget.clear_widgets()
        
        
    def delete_form(self,form_title):
        cursor.close()
        with open("logged.txt" , "r") as login_ac:
            log = login_ac.readlines()
            
        if(len(log) == 3):
            self.root.current = "admin_dashboard"
            table = self.make_table_name(log[0],log[2])
            
            cursor.execute(f"delete from {table} where form_title = %s" , (form_title,))
            
    def visitor_calc(self):
        
        
        
        users = []
        
        with open("logged.txt" , "r") as frm:
            admin = frm.readlines()
            
        forms = []
        
        visitors = dict()
        table = self.make_table_name(admin[0],admin[2])
        cursor.execute(f"select * from {table}")
        
        for form in cursor.fetchall():
            forms.append(form[2])
            visitors[form[2]] = 0
        
        cursor.execute("select * from user_login")
        
        for user in cursor.fetchall():
            users.append(user[0])
            
        for name in users:
            cursor.execute(f"select * from user_{name.lower()}")
            for u_form in cursor.fetchall():
                if(u_form[1] in forms  and admin[2] == u_form[0]):
                    visitors[u_form[1]] += 1
        
        print(visitors)    
        self.add_bar(visitors)
                    
                             
    
    def add_bar(self, visitors):
        self.card_grid = self.root.ids.graph_grid
        self.legend_grid = self.root.ids.legend
        self.x_axis = self.root.ids.x_axis
        self.y_axis_grid = self.root.ids.y_axis
        self.clear_all(self.card_grid)

        if not visitors:
            return

        values = list(visitors.values())
        max_value = max(values)
        form_list = list(visitors.keys())
        
        count = -1
        
        self.clear_all(self.legend_grid)   
        
        for frm, value in visitors.items():
            if max_value > 0:
                height = value / max_value
            else:
                height = 0.02
                
            count += 1

            
            
            self.graph_bar(height, self.card_grid , count , self.legend_grid , form_list)
        
        
        
        self.y_values(max_value , self.y_axis_grid) 
            

        # dash_btn = self.root.ids.dashboard_btn
        # dash_btn.bind(
        #     on_release=self.graph_scr()
        # )
            
            
            
    def graph_bar(self,h,card_grid , count , legend , form_list):
        
        
        
        if (h > 0.1):
            height = 370 * h
            
        else  : 
            height = 15
        bar_card = MDCard(
            size_hint_x = None,
            size_hint_y = None,
            width = "35dp",
            height = f"{height}dp",
            radius = [0,0,0,0],
            pos_hint= {"center_x" : 0.5,"center_y" : 0}
        )
        
        form_ab = MDLabel(
            text = f"F-{count+1}",
            top = 0.5,
            font_size = "8dp",
            halign = "center",
        )
        
        bar_card.add_widget(form_ab)
        card_grid.add_widget(bar_card)
        
        card_grid.cols += 1
        
        l_val = MDFlatButton(
            text = f"F-{count+1} : {form_list[count]}",
            font_size = "15dp",
            pos_hint = {"center_x" : 0.5},
            )
                
        legend.add_widget(l_val)
        legend.rows += 1
        
    def graph_scr(self):
        self.root.current = "form_dashboard"
        
    def y_values(self,m_val,y_grid):
        
        self.clear_all(y_grid)
        
        val1 = MDLabel(
            text = f"{int(m_val)}",
            font_size = "10dp",
            top = 0.1
        )
        
        val2 = MDLabel(
            text = f"{int(m_val * (3/4))}",
            font_size = "10dp",
            top = 0.1
             )
        
        val3 = MDLabel(
            text = f"{int(m_val/2)}",
            font_size = "10dp",
            top = 0.1
        )
        
        val4 = MDLabel(
            text = f"{int(m_val/4)}",
            font_size = "10dp",
            top = 0.1
        )
        
        val5 = MDLabel(
            text = f"0",
            font_size = "10dp",
            top = 0.1
        )
        
        y_grid.add_widget(val1)
        y_grid.add_widget(val2)
        y_grid.add_widget(val3)
        y_grid.add_widget(val4)
        y_grid.add_widget(val5)
        
        
    def download(self):
        
        if os.path.exists(f"{self.form_title}_{self.file_name}.txt"):
            download_file(f"{self.form_title}_{self.file_name}.txt")
            
        else:
            pass
        
    
        
        
    
FormApp().run()