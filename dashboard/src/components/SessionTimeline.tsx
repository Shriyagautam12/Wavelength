// Per-minute engagement timeline for the running (or finished) session.
// Week 5 TODO: feed real AggregatedStats history; click a dip to inspect
// that segment; Week 7 overlays LLM content annotations here.

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

const placeholder = Array.from({ length: 12 }, (_, i) => ({
  minute: i * 5,
  attentive: Math.round(60 + 30 * Math.sin(i / 2)),
}));

export function SessionTimeline() {
  return (
    <div style={{ flex: 1, minWidth: 420, height: 220 }}>
      <ResponsiveContainer>
        <LineChart data={placeholder}>
          <XAxis dataKey="minute" unit="m" />
          <YAxis domain={[0, 100]} unit="%" />
          <Tooltip />
          <Line
            type="monotone"
            dataKey="attentive"
            stroke="#2f6fed"
            strokeWidth={2}
            dot={false}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
