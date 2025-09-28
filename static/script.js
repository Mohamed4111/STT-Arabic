
document.addEventListener('DOMContentLoaded', () => {
    const startButton = document.getElementById('startButton');
    const stopButton = document.getElementById('stopButton');
    const statusDiv = document.getElementById('status');
    const transcriptionText = document.getElementById('transcriptionText');

    let mediaRecorder;
    let audioChunks = [];

    startButton.addEventListener('click', async () => {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);

            mediaRecorder.onstart = () => {
                audioChunks = [];
                startButton.disabled = true;
                stopButton.disabled = false;
                statusDiv.textContent = 'جاري التسجيل...';
                transcriptionText.textContent = '';
            };

            mediaRecorder.ondataavailable = event => {
                audioChunks.push(event.data);
            };

            mediaRecorder.onstop = async () => {
                startButton.disabled = false;
                stopButton.disabled = true;
                statusDiv.textContent = 'جاري المعالجة...';

                const audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
                const formData = new FormData();
                formData.append('audio', audioBlob, 'recording.wav');

                try {
                    const response = await fetch('/transcribe', {
                        method: 'POST',
                        body: formData
                    });

                    const result = await response.json();

                    if (response.ok) {
                        transcriptionText.textContent = result.text;
                        statusDiv.textContent = 'تم التسجيل بنجاح.';
                    } else {
                        throw new Error(result.error || 'An unknown error occurred.');
                    }

                } catch (error) {
                    console.error('Error during transcription:', error);
                    statusDiv.textContent = 'حدث خطأ أثناء النسخ.';
                    transcriptionText.textContent = error.message;
                }
            };

            mediaRecorder.start();
        } catch (error) {
            console.error('Error accessing microphone:', error);
            statusDiv.textContent = 'لم يتم الوصول إلى الميكروفون. يرجى السماح بالوصول.';
        }
    });

    stopButton.addEventListener('click', () => {
        if (mediaRecorder && mediaRecorder.state === 'recording') {
            mediaRecorder.stop();
        }
    });
});
