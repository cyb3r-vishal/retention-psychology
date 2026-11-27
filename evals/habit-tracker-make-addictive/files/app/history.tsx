import { useEffect, useState } from 'react';
import { FlatList, Text, View } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';

export default function History() {
  const [entries, setEntries] = useState<any[]>([]);
  useEffect(() => {
    AsyncStorage.getItem('entries').then((raw) => setEntries(JSON.parse(raw ?? '[]')));
  }, []);
  return (
    <FlatList
      data={entries}
      keyExtractor={(e) => String(e.at)}
      renderItem={({ item }) => <Text style={{ padding: 12 }}>{item.habit}: {item.minutes} min</Text>}
      ListEmptyComponent={<View style={{ padding: 24 }}><Text>No entries.</Text></View>}
    />
  );
}
