interface ShippingZone {
  name: string;
  baseCharge: number;
  freeShippingThreshold: number;
}

const shippingZones: Record<string, ShippingZone> = {
  pudukkottai_city: {
    name: 'Pudukkottai City',
    baseCharge: 30,
    freeShippingThreshold: 1
  },
  pudukkottai_rural: {
    name: 'Pudukkottai Rural',
    baseCharge: 40,
    freeShippingThreshold: 1
  },
  trichy_city: {
    name: 'Trichy City',
    baseCharge: 60,
    freeShippingThreshold: 1
  },
  trichy_rural: {
    name: 'Trichy Rural',
    baseCharge: 80,
    freeShippingThreshold: 1
  },
  nearby_districts: {
    name: 'Nearby Districts',
    baseCharge: 100,
    freeShippingThreshold: 1
  },
  tamil_nadu: {
    name: 'Tamil Nadu',
    baseCharge: 120,
    freeShippingThreshold: 1
  },
  other_states: {
    name: 'Other States/Worldwide',
    baseCharge: 150,
    freeShippingThreshold: 1
  }
};

const zoneRanges = {
  pudukkottai_city: [
    { start: 622001, end: 622003 }
  ],
  pudukkottai_rural: [
    { start: 622004, end: 622515 }
  ],
  trichy_city: [
    { start: 620001, end: 620020 }
  ],
  trichy_rural: [
    { start: 620021, end: 621220 }
  ],
  nearby_districts: [
    { start: 621301, end: 621399 },
    { start: 622601, end: 622699 },
    { start: 623001, end: 623099 },
    { start: 610001, end: 610099 }
  ],
  tamil_nadu: [
    { start: 600000, end: 659999 }
  ],
  other_states: [
    { start: 100000, end: 999999 }
  ]
};

export const getShippingZone = (pincode: string): ShippingZone => {
  // Try to convert to a number if possible, else use fallback
  const numericPincode = Number(pincode);
  if (!isNaN(numericPincode)) {
    for (const [zoneName, ranges] of Object.entries(zoneRanges)) {
      for (const range of ranges) {
        if (numericPincode >= range.start && numericPincode <= range.end) {
          return shippingZones[zoneName];
        }
      }
    }
  }
  // If pincode is non-numeric (international), always assign to world/other_states
  return shippingZones.other_states;
};

export const calculateShippingCharge = (
  pincode: string,
  cartTotal: number,
  deliveryMethod: 'delivery' | 'pickup'
): { charge: number; zoneName: string } => {
  if (deliveryMethod === 'pickup') {
    return { charge: 0, zoneName: 'Store Pickup' };
  }
  const zone = getShippingZone(pincode);

  // Free shipping: total must be greater than the threshold
  if (cartTotal > zone.freeShippingThreshold) {
    return { charge: 0, zoneName: zone.name };
  }
  return {
    charge: zone.baseCharge,
    zoneName: zone.name
  };
};
