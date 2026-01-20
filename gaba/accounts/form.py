from django import forms

class RegisterForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'w-full border-2 border-orange-600 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-orange-500',
            'placeholder': 'Nom d\'utilisateur'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'w-full border-2 border-orange-600 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-orange-500',
            'placeholder': 'Adresse email'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'w-full border-2 border-orange-600 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-orange-500',
            'placeholder': 'Mot de passe'
        })
    )
