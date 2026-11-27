import { Link } from 'expo-router';
import { ScrollView, Text, View, Pressable } from 'react-native';

// Home: a menu of everything the app can do.
export default function Home() {
  return (
    <ScrollView contentContainerStyle={{ padding: 24 }}>
      <Text style={{ fontSize: 28, fontWeight: '700' }}>Tiny Habits</Text>
      <Text style={{ marginTop: 8, color: '#666' }}>Welcome back. What would you like to do?</Text>
      {[
        { href: '/settings', label: 'Settings' },
        { href: '/history', label: 'History' },
        { href: '/stats', label: 'Statistics' },
        { href: '/habits', label: 'Manage habits' },
        { href: '/log', label: 'Log a habit' },
      ].map((item) => (
        <Link key={item.href} href={item.href} asChild>
          <Pressable style={{ paddingVertical: 14, borderBottomWidth: 1, borderColor: '#eee' }}>
            <Text style={{ fontSize: 16 }}>{item.label}</Text>
          </Pressable>
        </Link>
      ))}
    </ScrollView>
  );
}
