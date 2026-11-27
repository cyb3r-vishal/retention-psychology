import { Alert } from 'react-native';

// A badge for every fifth entry.
export async function checkBadge(count: number) {
  if (count % 5 === 0) {
    Alert.alert('Badge unlocked!', `You logged ${count} habits. Keep it up!`);
  }
}
