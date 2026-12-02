import pandas as pd

# Read the dataset
df = pd.read_csv('/data/training/tickets.csv')

# Write your solution below
df = df[df['status'].str.strip() == 'Resolved'].copy()
limits = {'High': 4, 'Medium': 8, 'Low': 24}
df['sla_limit_hours'] = df['priority'].str.strip().map(limits)
df['sla_met'] = (df['resolution_hours'] <= df['sla_limit_hours']).astype(int)
summary = df.groupby('support_team').agg(
    resolved_tickets=('ticket_id', 'count'),
    sla_met_tickets=('sla_met', 'sum'),
    average_resolution_hours=('resolution_hours', 'mean')
).reset_index()
summary['sla_percentage'] = (summary['sla_met_tickets'] / summary['resolved_tickets'] * 100).round(2)
summary['average_resolution_hours'] = summary['average_resolution_hours'].round(2)
summary = summary.sort_values(
    by=['sla_percentage', 'average_resolution_hours'],
    ascending=[False, True]
).reset_index(drop=True)

# Store the final DataFrame in result
result = summary[['support_team', 'resolved_tickets', 'sla_met_tickets',
                  'sla_percentage', 'average_resolution_hours']]

# Display the result
print(result)

# Save the final output
result.to_csv('/code/output.csv', index=False)