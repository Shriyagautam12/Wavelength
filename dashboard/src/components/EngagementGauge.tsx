// Live class engagement gauge (Recharts RadialBarChart).
// Week 5 TODO: animate transitions, color bands (green >70, amber 40-70, red <40).

import {
  RadialBarChart,
  RadialBar,
  PolarAngleAxis,
  ResponsiveContainer,
} from "recharts";

export function EngagementGauge({ attentivePercent }: { attentivePercent: number }) {
  const data = [{ name: "attentive", value: attentivePercent }];
  const color =
    attentivePercent > 70 ? "#2f9e6e" : attentivePercent > 40 ? "#e8973a" : "#d64545";

  return (
    <div style={{ width: 260, height: 220, textAlign: "center" }}>
      <ResponsiveContainer>
        <RadialBarChart
          innerRadius="70%"
          outerRadius="100%"
          data={data}
          startAngle={210}
          endAngle={-30}
        >
          <PolarAngleAxis type="number" domain={[0, 100]} tick={false} />
          <RadialBar dataKey="value" cornerRadius={8} fill={color} />
        </RadialBarChart>
      </ResponsiveContainer>
      <strong style={{ fontSize: 22 }}>{attentivePercent}% attentive</strong>
    </div>
  );
}
