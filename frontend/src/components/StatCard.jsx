function StatCard({ title, value, helper }) {
  return (
    <article className="stat-card">
      <p>{title}</p>
      <h3>{value}</h3>
      <span>{helper}</span>
    </article>
  );
}

export default StatCard;
