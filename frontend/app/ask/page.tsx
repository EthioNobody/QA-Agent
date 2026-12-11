"use client";

import { useState } from "react";

import {
  askQuestion,
} from "@/services/api";

export default function AskPage() {

  const [question, setQuestion]
    = useState("");

  const [answer, setAnswer]
    = useState("");

  const submit = async () => {

    const result =
      await askQuestion(
        question
      );

    setAnswer(
      result.data.answer
    );
  };

  return (

    <main className="p-8">

      <h1 className="text-3xl font-bold">

        Ask QA

      </h1>

      <textarea

        className="border w-full p-4 mt-4"

        rows={5}

        value={question}

        onChange={(e) =>
          setQuestion(
            e.target.value
          )
        }

      />

      <button

        className="bg-black text-white px-4 py-2 mt-4"

        onClick={submit}

      >

        Ask

      </button>

      {answer && (

        <div className="mt-8">

          <h2 className="font-bold">

            Answer

          </h2>

          <pre>

            {answer}

          </pre>

        </div>

      )}

    </main>

  );
}