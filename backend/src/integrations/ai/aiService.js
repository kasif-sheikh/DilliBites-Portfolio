const aiClient = require('../../config/aiClient');
const logger = require('../../config/logger');
const { AIServiceError } = require('../../common/errors');

const TIMEOUTS = {
  search: 5000,
  recommend: 8000,
  chat: 30000,
  summary: 20000,
  import: 60000,
};

const handleAIError = (err, fallback) => {
  const status = err.response?.status;

  logger.error('AI service error', {
    status,
    message: err.message,
    url: err.config?.url,
    response: err.response?.data,
  });

  if (status === 400) throw err;
  if (status === 404) throw err;

  if (status === 429) {
    throw new AIServiceError('AI service rate limit reached');
  }

  if (fallback !== undefined) {
    return fallback;
  }

  throw new AIServiceError('AI service is currently unavailable');
};

const semanticSearch = async (query, location, filters = {}) => {
  try {
    const { data } = await aiClient.post(
      '/api/v1/semantic-search/query',
      {
        query,
        location: location || null,
        filters: filters || null,
      },
      {
        timeout: TIMEOUTS.search,
      }
    );

    return data;
  } catch (err) {
    return handleAIError(err, { results: [] });
  }
};

const getRecommendations = async (userId, location, filters = {}) => {
  try {
    const { data } = await aiClient.post(
      '/api/v1/recommendations/rank',
      {
        query: 'street food',
        location: location || null,
        filters: filters || null,
      },
      {
        timeout: TIMEOUTS.recommend,
      }
    );

    return data;
  } catch (err) {
    return handleAIError(err, null);
  }
};

const chat = async (userId, message, location) => {
  try {
    logger.info('Sending chat request to AI service', {
      message,
      location,
      userId,
    });

    const { data } = await aiClient.post(
      '/api/v1/rag/chat',
      {
        query: message,
        location: location || null,
        top_k: 3,
        collection_name: 'reviews',
      },
      {
        timeout: TIMEOUTS.chat,
      }
    );

    logger.info('AI chat response received', {
      success: data?.success,
      hasData: !!data?.data,
    });

    /*
     * FastAPI returns:
     *
     * {
     *   success: true,
     *   data: {
     *     response: "...",
     *     context: [...]
     *   }
     * }
     */

    const result = data?.data ?? data;

    return {
      response:
        result?.response ??
        result?.reply ??
        'Unable to process your request.',

      context: Array.isArray(result?.context)
        ? result.context
        : [],
    };
  } catch (err) {
    logger.error('AI chat failed', {
      message: err.message,
      status: err.response?.status,
      response: err.response?.data,
      url: err.config?.url,
    });

    return handleAIError(err, {
      response:
        'AI assistant is currently unavailable. Please try again later.',
      context: [],
    });
  }
};

const getReviewSummary = async (vendorId, reviewIds) => {
  try {
    const { data } = await aiClient.post(
      '/api/v1/summaries/review',
      {
        vendor_id: vendorId,
      },
      {
        timeout: TIMEOUTS.summary,
      }
    );

    return data;
  } catch (err) {
    return handleAIError(err, { summary: null });
  }
};

const embedReview = async (reviewId, vendorId, text, rating) => {
  try {
    const { data } = await aiClient.post(
      '/api/v1/embeddings/reviews',
      {
        review_id: reviewId,
        vendor_id: vendorId,
        text,
        rating,
      },
      {
        timeout: TIMEOUTS.import,
      }
    );

    return data;
  } catch (err) {
    logger.error('Failed to embed review', {
      reviewId,
      message: err.message,
    });

    return null;
  }
};

module.exports = {
  semanticSearch,
  getRecommendations,
  chat,
  getReviewSummary,
  embedReview,
};