from django.shortcuts import render
from .filter import parse_array, filter_array  # Changed from filter_script to filter

def home(request):
    context = {
        'original_array': [],
        'filtered_array': [],
        'submitted_array': '',
        'filter_type': 'greater_than',
        'filter_value': '',
        'filter_description': '',
        'error': ''
    }
    
    if request.method == 'POST':
        array_input = request.POST.get('array_input', '')
        filter_type = request.POST.get('filter_type', 'greater_than')
        filter_value = request.POST.get('filter_value', '')
        
        context['submitted_array'] = array_input
        context['filter_type'] = filter_type
        context['filter_value'] = filter_value
        
        if array_input:
            original_array = parse_array(array_input)
            context['original_array'] = original_array
            
            filtered_array, description = filter_array(original_array, filter_type, filter_value)
            context['filtered_array'] = filtered_array
            context['filter_description'] = description
            
            if not filtered_array and original_array:
                context['error'] = 'No items matched your filter criteria'
        else:
            context['error'] = 'Please enter an array'
    
    return render(request, 'main/home.html', context)