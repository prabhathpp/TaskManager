from django.shortcuts import render,redirect

from django.views.generic import View

from task.forms import AddtaskForm,SignUpForm,LoginForm

from django.contrib.auth import authenticate,login,logout

from django.contrib.auth.models import User

from task.models import Task

from task.decorators import is_authenticate

from django.utils.decorators import method_decorator

from django.contrib import messages
# Create your views here.


@method_decorator(is_authenticate,name='dispatch')
class AddTaskView(View):

    template_name = 'add_task.html'

    form_class = AddtaskForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class

        return render(request,self.template_name,{'form':form_instance})
    
    def  post(self,request,*args,**kwargs):

        form_instance = self.form_class(request.POST)

        if form_instance.is_valid():

            form_instance.instance.owner = request.user

            form_instance.save()

            print('saved')

            messages.success(request,"Task Addded successfully!")
            return redirect('listtask')
        return redirect(request,self.template_name,{'form':form_instance})
    
class SignUpView(View):

    template_name = 'signup.html'

    from_class = SignUpForm

    def get(self,request,*args,**kwargs):

        form_instance = self.from_class()

        return render(request,self.template_namne,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        form_instance = self.from_class(request.POST)

        if form_instance.is_valid():

            data = form_instance.cleaned_data

            User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password1']
            )
            print(User)


            return redirect('login')
        
        return render(request,self.template_name,{'form':form_instance})
    
class LoginView(View):

    template_name = 'login.html'

    form_class = LoginForm

    def get(self,request,*args,**kwargs):

        form_instance = self.form_class()

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        form_instance = self.form_class(request.POST)

        if form_instance.is_valid():

            uname = form_instance.cleaned_data.get('username')

            pwd = form_instance.cleaned_data.get('password')

            user_object = authenticate(request,username=uname,password=pwd)

            if user_object:

                login(request,user_object)

                return redirect('addtask')
        messages.success(request,'Login Successful')   
        return render(request,self.template_name,{'form':form_instance})
    

@method_decorator(is_authenticate,name='dispatch')
class ListTaskView(View):

    template_name = 'list_task.html'

    def get(self,request,*args,**kwargs):

        data = Task.objects.filter(owner=request.user)

        return render(request,self.template_name,{'data':data})


@method_decorator(is_authenticate,name='dispatch')
class DetailView(View):

    template_name = 'detail_view.html'

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        data = Task.objects.get(id=id)

        return render(request,self.template_name,{'data':data})


@method_decorator(is_authenticate,name='dispatch')
class DeleteTaskView(View):

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        Task.objects.get(id=id).delete()

        messages.success(request,'Item Deleted')
        return redirect('listtask')


@method_decorator(is_authenticate,name='dispatch')
class UpdateTaskView(View):

    template_name = 'update_task.html'

    form_class = AddtaskForm

    def get(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        form_object = Task.objects.get(id=id)

        form_instance = self.form_class(instance=form_object)

        return render(request,self.template_name,{'form':form_instance})
    
    def post(self,request,*args,**kwargs):

        id = kwargs.get('pk')

        current_object = Task.objects.get(id=id)

        form_instance = self.form_class(request.POST,instance=current_object)


        if form_instance.is_valid():

            form_instance.save()

            messages.success(request,'Updated')
            return redirect('listtask')
        
        return render(request,self.template_name,{'form':form_instance})


@method_decorator(is_authenticate,name='dispatch')
class LogoutView(View):

    def get(self,request,*args,**kwargs):

        logout(request)

        return redirect('login')


            




    


            



    



