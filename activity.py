def activity_Selection(activity_list):
    activity_list.sort(key=lambda x: x[2])
    selected_activity = [activity_list[0]]
    finish_time = activity_list[0][2]
    for activity in activity_list[1:]:
        if activity[1] >= finish_time:
            selected_activity.append(activity[0])
            finish_time = activity[2]
    return selected_activity

activity_list = [('A1',3,5), ('A2',2,7), ('A3',11,6), ('A4',2,3), ('A5',12,1)]
print(activity_Selection(activity_list))