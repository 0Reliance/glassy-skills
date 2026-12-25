# Buttons that do something

A board can't change your notes by itself. It can answer a question that is linked to it, after a click, as
the person who clicked. **This needs a Glassy you run.** On our cloud the button gets no reply, so link to
the note or question instead.

**Open the board in the full view,** at `/#/canvas/<id>`. In Glassy 2.84.0 these buttons are refused in the smaller
window that opens from a note, with "A board can't do that."

A board can't answer a question that isn't linked to it, or one that was asked of somebody else.

Glassy also has board actions for ticking an item, adding one and finishing a job. They are left out here
because we have not run them from a board yet.

## Answer a question from the board

The question has to be linked to the board, and the board has to know the question. So the order is:

1. Publish the board and keep its id.
2. Ask with `glassy_request_review`: `linked_type: "canvas"`, `linked_id` set to the board's id, and
   `choices` spelled exactly as the buttons are.
3. Put the question's id in the board's data and update the board.

[family-fridge](boards/family-fridge/) has this built in. Give a paper with `"kind": "ask"` a `reviewId`
and its options become buttons.

The code, if you draw your own:

```html
<button id="yes">Pinecrest</button> <span id="said" aria-live="polite"></span>
<script>
document.getElementById('yes').onclick = () => {
  const requestId = 'a' + Date.now(), said = document.getElementById('said');
  const done = (e) => {
    if (e.source !== parent || e.data?.type !== 'glassy-canvas-action-result' || e.data.requestId !== requestId) return;
    clearTimeout(timer); removeEventListener('message', done);
    said.textContent = e.data.ok ? 'Answered.' : e.data.error;
  };
  const timer = setTimeout(() => {
    removeEventListener('message', done);
    said.textContent = 'No reply. Answer it under Decisions on Today.';
  }, 8000);
  addEventListener('message', done);
  parent.postMessage({ type: 'glassy-canvas-action', requestId, action: 'answer',
    reviewId: 'THE-QUESTION-ID', choice: 'Pinecrest' }, '*');
};
</script>
```

Always show what came back. A button that looks pressed when nothing was saved is worse than no button.

After the answer, refresh the board so it shows the decision and not the question.
