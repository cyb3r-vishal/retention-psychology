import { useState } from 'react';
import { router } from 'expo-router';
import { Button, Text, TextInput, View } from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { checkBadge } from '@/lib/badges';

// Logging takes three steps: pick the habit, type how long, add a note, then save.
export default function Log() {
  const [step, setStep] = useState(1);
  const [habit, setHabit] = useState('');
  const [minutes, setMinutes] = useState('');
  const [note, setNote] = useState('');

  async function save() {
    const raw = (await AsyncStorage.getItem('entries')) ?? '[]';
    const entries = JSON.parse(raw);
    entries.push({ habit, minutes: Number(minutes), note, at: Date.now() });
    await AsyncStorage.setItem('entries', JSON.stringify(entries));
    await checkBadge(entries.length);
    router.replace('/'); // back to the menu
  }

  return (
    <View style={{ padding: 24, gap: 12 }}>
      <Text>Step {step} of 3</Text>
      {step === 1 && (
        <>
          <Text>Which habit?</Text>
          <TextInput value={habit} onChangeText={setHabit} placeholder="Type the habit name" />
          <Button title="Next" onPress={() => setStep(2)} />
        </>
      )}
      {step === 2 && (
        <>
          <Text>How many minutes?</Text>
          <TextInput value={minutes} onChangeText={setMinutes} keyboardType="number-pad" />
          <Button title="Next" onPress={() => setStep(3)} />
        </>
      )}
      {step === 3 && (
        <>
          <Text>Any notes? (required)</Text>
          <TextInput value={note} onChangeText={setNote} multiline />
          <Button title="Save" onPress={save} disabled={!note} />
        </>
      )}
    </View>
  );
}
