// Express 4 does not catch rejected promises; without this a failed query kills the process.
export const wrap = (handler) => (req, res, next) => handler(req, res, next).catch(next);

export const isString = (v, max = 254) => typeof v === 'string' && v.length > 0 && v.length <= max;
