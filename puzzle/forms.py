from django import forms

class PuzzleForm(forms.Form):
  number=forms.IntegerField(label='Enter a number')
  text=forms.CharField(label='Enter text', max_length=100)