def wait_time_report(raw_data, target_str):
    clean_data = " ".join(raw_data.split())
    dept_dict = {}
    entries = clean_data.split("|")
    for entry in entries:
        parts = entry.split(":")
        name = parts[0].strip()
        time = int(parts[1].strip())
        dept_dict[name] = time
    num_depts = len(dept_dict)
    all_times = list(dept_dict.values())
    avg_wait = round(sum(all_times) / num_depts, 1)
    longest_dept = ""
    longest_val = -1
    shortest_dept = ""
    shortest_val = float('inf')
    for dept, t in dept_dict.items():
        if t > longest_val:
            longest_val = t
            longest_dept = dept
        if t < shortest_val:
            shortest_val = t
            shortest_dept = dept
    longest_str = f"{longest_dept} ({longest_val} min)"
    shortest_str = f"{shortest_dept} ({shortest_val} min)"    
    target_int = int(target_str)
    above_count = 0
    for t in all_times:
        if t >= target_int:
            above_count += 1
    ranking_list = []
    for dept, t in dept_dict.items():
        ranking_list.append((t, dept))
    ranking_list.sort(key=lambda x: x[0], reverse=True)
    ranking_parts = []
    for i in range(len(ranking_list)):
        t, name = ranking_list[i]
        ranking_parts.append(f"{i+1}. {name} ({t})")
    ranking_final_str = ", ".join(ranking_parts)
    return {
        "departments": num_depts,
        "average": avg_wait,
        "longest_wait": longest_str,
        "shortest_wait": shortest_str,
        "above_target": above_count,
        "ranking": ranking_final_str
    }
# Funksiyani tekshirib go'ramz
data = " ER: 42 | Radiology: 28 | Lab: 15 | Pharmacy: 22 | Surgery Prep: 65 "
limit = "30"
report = wait_time_report(data, limit)
print(report)