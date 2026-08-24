import type { IconType } from "react-icons";
import { SiAmericanexpress, SiApplepay, SiMastercard, SiPaypal, SiVisa } from "react-icons/si";

const paymentMethods: { label: string; Icon: IconType }[] = [
  { label: "Visa", Icon: SiVisa },
  { label: "Mastercard", Icon: SiMastercard },
  { label: "American Express", Icon: SiAmericanexpress },
  { label: "PayPal", Icon: SiPaypal },
  { label: "Apple Pay", Icon: SiApplepay },
];

type PaymentMarksProps = {
  showLabel?: boolean;
};

export default function PaymentMarks({ showLabel = false }: PaymentMarksProps) {
  return (
    <div className="flex flex-wrap items-center justify-center gap-x-6 gap-y-3 md:justify-end" aria-label="Accepted payment methods">
      {showLabel && (
        <span className="whitespace-nowrap text-[10px] font-semibold uppercase tracking-[0.24em] text-text-muted">
          ACCEPTED PAYMENTS
        </span>
      )}
      <div className="flex items-center gap-5 text-steel/75" role="list">
        {paymentMethods.map(({ label, Icon }) => (
          <span
            key={label}
            className="inline-flex h-6 min-w-7 items-center justify-center transition-colors hover:text-cream"
            role="listitem"
            title={label}
            aria-label={label}
          >
            <Icon className="h-[18px] w-auto max-w-[36px]" aria-hidden="true" />
          </span>
        ))}
      </div>
    </div>
  );
}
