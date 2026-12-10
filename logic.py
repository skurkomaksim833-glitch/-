import random


SHIFT_MINUTES = 120


def make_customers(clients_per_hour, service_time_min):
  
    customers = []
    average_interval = 60.0 / clients_per_hour
    current_time = 0.0

    while current_time < SHIFT_MINUTES:
        min_service = service_time_min / 2
        max_service = service_time_min * 1.5
        service_time = random.uniform(min_service, max_service)

        customer = [current_time, service_time]
        customers.append(customer)

        min_interval = average_interval / 2
        max_interval = average_interval * 1.5
        interval = random.uniform(min_interval, max_interval)
        current_time = current_time + interval

    return customers


def find_free_barista(free_times):
    best_index = 0
    best_time = free_times[0]

    for index in range(1, len(free_times)):
        if free_times[index] < best_time:
            best_time = free_times[index]
            best_index = index

    return best_index


def simulate_shift(customers, baristas, patience_min):
    free_times = []
    for i in range(baristas):
        free_times.append(0.0)

    served = 0
    lost = 0
    total_wait = 0.0

    for customer in customers:
        arrival = customer[0]
        service_time = customer[1]

        barista_index = find_free_barista(free_times)
        start_time = free_times[barista_index]

        if start_time < arrival:
            start_time = arrival

        wait = start_time - arrival

        if wait > patience_min:
            lost = lost + 1
            continue

        served = served + 1
        total_wait = total_wait + wait

        free_times[barista_index] = start_time + service_time

    if served > 0:
        average_wait = total_wait / served
    else:
        average_wait = 0.0

    result = [lost, average_wait]
    return result


def calculate_total_cost(baristas, lost, salary_per_hour, profit_per_customer):
    shift_hours = SHIFT_MINUTES / 60.0
    salary = baristas * shift_hours * salary_per_hour
    lost_profit = lost * profit_per_customer
    total = salary + lost_profit
    return total


def compare_options(customers, max_baristas, patience_min, salary_per_hour, profit_per_customer):
    options = []

    for baristas in range(1, max_baristas + 1):
        shift_result = simulate_shift(customers, baristas, patience_min)
        lost = shift_result[0]
        average_wait = shift_result[1]

        total = calculate_total_cost(
            baristas,
            lost,
            salary_per_hour,
            profit_per_customer,
        )

        option = [baristas, lost, average_wait, total]
        options.append(option)

    return options


def find_best_option(options):
    best = options[0]

    for option in options:
        if option[3] < best[3]:
            best = option

    return best
