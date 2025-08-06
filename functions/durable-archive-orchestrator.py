import azure.durable_functions as df

def orchestrator_function(context: df.DurableOrchestrationContext):
    cutoff_date = context.get_input()
    records = yield context.call_activity('GetOldRecords', cutoff_date)

    tasks = []
    for record in records:
        tasks.append(context.call_activity('ArchiveSingleRecord', record))

    yield context.task_all(tasks)
    return 'Archival Complete'

main = df.Orchestrator.create(orchestrator_function)
