{
'name': 'Task 1: Manager TimeOff',
'version': '1.0',
'summary': 'Manager can manage time off only for employees under him.',
'depends': ['hr', 'hr_holidays'],
'data': [

    'security/groups.xml',
    'security/rules.xml',
    'views/hr_leave_view.xml',
],
'application': False,
}