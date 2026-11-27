import * as Notifications from 'expo-notifications';

// Asked on first launch, before the user has done anything.
export async function setupNotifications() {
  await Notifications.requestPermissionsAsync();
  await Notifications.cancelAllScheduledNotificationsAsync();
  // Every day at 9:00, whatever the user's routine.
  await Notifications.scheduleNotificationAsync({
    content: { title: 'Tiny Habits', body: 'We miss you! Come back and log your habits.' },
    trigger: { type: Notifications.SchedulableTriggerInputTypes.DAILY, hour: 9, minute: 0 },
  });
}
