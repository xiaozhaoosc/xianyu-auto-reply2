package com.xyun.platform.grpc;

import static io.grpc.MethodDescriptor.generateFullMethodName;

/**
 * <pre>
 * 发货服务
 * </pre>
 */
@javax.annotation.Generated(
    value = "by gRPC proto compiler (version 1.68.2)",
    comments = "Source: delivery.proto")
@io.grpc.stub.annotations.GrpcGenerated
public final class DeliveryServiceGrpc {

  private DeliveryServiceGrpc() {}

  public static final java.lang.String SERVICE_NAME = "xyun.platform.DeliveryService";

  // Static method descriptors that strictly reflect the proto.
  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.MatchCardRequest,
      com.xyun.platform.grpc.MatchCardResponse> getMatchCardMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "MatchCard",
      requestType = com.xyun.platform.grpc.MatchCardRequest.class,
      responseType = com.xyun.platform.grpc.MatchCardResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.MatchCardRequest,
      com.xyun.platform.grpc.MatchCardResponse> getMatchCardMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.MatchCardRequest, com.xyun.platform.grpc.MatchCardResponse> getMatchCardMethod;
    if ((getMatchCardMethod = DeliveryServiceGrpc.getMatchCardMethod) == null) {
      synchronized (DeliveryServiceGrpc.class) {
        if ((getMatchCardMethod = DeliveryServiceGrpc.getMatchCardMethod) == null) {
          DeliveryServiceGrpc.getMatchCardMethod = getMatchCardMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.MatchCardRequest, com.xyun.platform.grpc.MatchCardResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "MatchCard"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.MatchCardRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.MatchCardResponse.getDefaultInstance()))
              .setSchemaDescriptor(new DeliveryServiceMethodDescriptorSupplier("MatchCard"))
              .build();
        }
      }
    }
    return getMatchCardMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.DeliveryLogRequest,
      com.xyun.platform.grpc.Empty> getWriteDeliveryLogMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "WriteDeliveryLog",
      requestType = com.xyun.platform.grpc.DeliveryLogRequest.class,
      responseType = com.xyun.platform.grpc.Empty.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.DeliveryLogRequest,
      com.xyun.platform.grpc.Empty> getWriteDeliveryLogMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.DeliveryLogRequest, com.xyun.platform.grpc.Empty> getWriteDeliveryLogMethod;
    if ((getWriteDeliveryLogMethod = DeliveryServiceGrpc.getWriteDeliveryLogMethod) == null) {
      synchronized (DeliveryServiceGrpc.class) {
        if ((getWriteDeliveryLogMethod = DeliveryServiceGrpc.getWriteDeliveryLogMethod) == null) {
          DeliveryServiceGrpc.getWriteDeliveryLogMethod = getWriteDeliveryLogMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.DeliveryLogRequest, com.xyun.platform.grpc.Empty>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "WriteDeliveryLog"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.DeliveryLogRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.Empty.getDefaultInstance()))
              .setSchemaDescriptor(new DeliveryServiceMethodDescriptorSupplier("WriteDeliveryLog"))
              .build();
        }
      }
    }
    return getWriteDeliveryLogMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.OrderRequest,
      com.xyun.platform.grpc.OrderResponse> getGetOrderInfoMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "GetOrderInfo",
      requestType = com.xyun.platform.grpc.OrderRequest.class,
      responseType = com.xyun.platform.grpc.OrderResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.OrderRequest,
      com.xyun.platform.grpc.OrderResponse> getGetOrderInfoMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.OrderRequest, com.xyun.platform.grpc.OrderResponse> getGetOrderInfoMethod;
    if ((getGetOrderInfoMethod = DeliveryServiceGrpc.getGetOrderInfoMethod) == null) {
      synchronized (DeliveryServiceGrpc.class) {
        if ((getGetOrderInfoMethod = DeliveryServiceGrpc.getGetOrderInfoMethod) == null) {
          DeliveryServiceGrpc.getGetOrderInfoMethod = getGetOrderInfoMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.OrderRequest, com.xyun.platform.grpc.OrderResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "GetOrderInfo"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.OrderRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.OrderResponse.getDefaultInstance()))
              .setSchemaDescriptor(new DeliveryServiceMethodDescriptorSupplier("GetOrderInfo"))
              .build();
        }
      }
    }
    return getGetOrderInfoMethod;
  }

  /**
   * Creates a new async stub that supports all call types for the service
   */
  public static DeliveryServiceStub newStub(io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<DeliveryServiceStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<DeliveryServiceStub>() {
        @java.lang.Override
        public DeliveryServiceStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new DeliveryServiceStub(channel, callOptions);
        }
      };
    return DeliveryServiceStub.newStub(factory, channel);
  }

  /**
   * Creates a new blocking-style stub that supports unary and streaming output calls on the service
   */
  public static DeliveryServiceBlockingStub newBlockingStub(
      io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<DeliveryServiceBlockingStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<DeliveryServiceBlockingStub>() {
        @java.lang.Override
        public DeliveryServiceBlockingStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new DeliveryServiceBlockingStub(channel, callOptions);
        }
      };
    return DeliveryServiceBlockingStub.newStub(factory, channel);
  }

  /**
   * Creates a new ListenableFuture-style stub that supports unary calls on the service
   */
  public static DeliveryServiceFutureStub newFutureStub(
      io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<DeliveryServiceFutureStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<DeliveryServiceFutureStub>() {
        @java.lang.Override
        public DeliveryServiceFutureStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new DeliveryServiceFutureStub(channel, callOptions);
        }
      };
    return DeliveryServiceFutureStub.newStub(factory, channel);
  }

  /**
   * <pre>
   * 发货服务
   * </pre>
   */
  public interface AsyncService {

    /**
     */
    default void matchCard(com.xyun.platform.grpc.MatchCardRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.MatchCardResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getMatchCardMethod(), responseObserver);
    }

    /**
     */
    default void writeDeliveryLog(com.xyun.platform.grpc.DeliveryLogRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getWriteDeliveryLogMethod(), responseObserver);
    }

    /**
     */
    default void getOrderInfo(com.xyun.platform.grpc.OrderRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.OrderResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getGetOrderInfoMethod(), responseObserver);
    }
  }

  /**
   * Base class for the server implementation of the service DeliveryService.
   * <pre>
   * 发货服务
   * </pre>
   */
  public static abstract class DeliveryServiceImplBase
      implements io.grpc.BindableService, AsyncService {

    @java.lang.Override public final io.grpc.ServerServiceDefinition bindService() {
      return DeliveryServiceGrpc.bindService(this);
    }
  }

  /**
   * A stub to allow clients to do asynchronous rpc calls to service DeliveryService.
   * <pre>
   * 发货服务
   * </pre>
   */
  public static final class DeliveryServiceStub
      extends io.grpc.stub.AbstractAsyncStub<DeliveryServiceStub> {
    private DeliveryServiceStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected DeliveryServiceStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new DeliveryServiceStub(channel, callOptions);
    }

    /**
     */
    public void matchCard(com.xyun.platform.grpc.MatchCardRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.MatchCardResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getMatchCardMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void writeDeliveryLog(com.xyun.platform.grpc.DeliveryLogRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getWriteDeliveryLogMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void getOrderInfo(com.xyun.platform.grpc.OrderRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.OrderResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getGetOrderInfoMethod(), getCallOptions()), request, responseObserver);
    }
  }

  /**
   * A stub to allow clients to do synchronous rpc calls to service DeliveryService.
   * <pre>
   * 发货服务
   * </pre>
   */
  public static final class DeliveryServiceBlockingStub
      extends io.grpc.stub.AbstractBlockingStub<DeliveryServiceBlockingStub> {
    private DeliveryServiceBlockingStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected DeliveryServiceBlockingStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new DeliveryServiceBlockingStub(channel, callOptions);
    }

    /**
     */
    public com.xyun.platform.grpc.MatchCardResponse matchCard(com.xyun.platform.grpc.MatchCardRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getMatchCardMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.Empty writeDeliveryLog(com.xyun.platform.grpc.DeliveryLogRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getWriteDeliveryLogMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.OrderResponse getOrderInfo(com.xyun.platform.grpc.OrderRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getGetOrderInfoMethod(), getCallOptions(), request);
    }
  }

  /**
   * A stub to allow clients to do ListenableFuture-style rpc calls to service DeliveryService.
   * <pre>
   * 发货服务
   * </pre>
   */
  public static final class DeliveryServiceFutureStub
      extends io.grpc.stub.AbstractFutureStub<DeliveryServiceFutureStub> {
    private DeliveryServiceFutureStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected DeliveryServiceFutureStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new DeliveryServiceFutureStub(channel, callOptions);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.MatchCardResponse> matchCard(
        com.xyun.platform.grpc.MatchCardRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getMatchCardMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.Empty> writeDeliveryLog(
        com.xyun.platform.grpc.DeliveryLogRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getWriteDeliveryLogMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.OrderResponse> getOrderInfo(
        com.xyun.platform.grpc.OrderRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getGetOrderInfoMethod(), getCallOptions()), request);
    }
  }

  private static final int METHODID_MATCH_CARD = 0;
  private static final int METHODID_WRITE_DELIVERY_LOG = 1;
  private static final int METHODID_GET_ORDER_INFO = 2;

  private static final class MethodHandlers<Req, Resp> implements
      io.grpc.stub.ServerCalls.UnaryMethod<Req, Resp>,
      io.grpc.stub.ServerCalls.ServerStreamingMethod<Req, Resp>,
      io.grpc.stub.ServerCalls.ClientStreamingMethod<Req, Resp>,
      io.grpc.stub.ServerCalls.BidiStreamingMethod<Req, Resp> {
    private final AsyncService serviceImpl;
    private final int methodId;

    MethodHandlers(AsyncService serviceImpl, int methodId) {
      this.serviceImpl = serviceImpl;
      this.methodId = methodId;
    }

    @java.lang.Override
    @java.lang.SuppressWarnings("unchecked")
    public void invoke(Req request, io.grpc.stub.StreamObserver<Resp> responseObserver) {
      switch (methodId) {
        case METHODID_MATCH_CARD:
          serviceImpl.matchCard((com.xyun.platform.grpc.MatchCardRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.MatchCardResponse>) responseObserver);
          break;
        case METHODID_WRITE_DELIVERY_LOG:
          serviceImpl.writeDeliveryLog((com.xyun.platform.grpc.DeliveryLogRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty>) responseObserver);
          break;
        case METHODID_GET_ORDER_INFO:
          serviceImpl.getOrderInfo((com.xyun.platform.grpc.OrderRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.OrderResponse>) responseObserver);
          break;
        default:
          throw new AssertionError();
      }
    }

    @java.lang.Override
    @java.lang.SuppressWarnings("unchecked")
    public io.grpc.stub.StreamObserver<Req> invoke(
        io.grpc.stub.StreamObserver<Resp> responseObserver) {
      switch (methodId) {
        default:
          throw new AssertionError();
      }
    }
  }

  public static final io.grpc.ServerServiceDefinition bindService(AsyncService service) {
    return io.grpc.ServerServiceDefinition.builder(getServiceDescriptor())
        .addMethod(
          getMatchCardMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.MatchCardRequest,
              com.xyun.platform.grpc.MatchCardResponse>(
                service, METHODID_MATCH_CARD)))
        .addMethod(
          getWriteDeliveryLogMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.DeliveryLogRequest,
              com.xyun.platform.grpc.Empty>(
                service, METHODID_WRITE_DELIVERY_LOG)))
        .addMethod(
          getGetOrderInfoMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.OrderRequest,
              com.xyun.platform.grpc.OrderResponse>(
                service, METHODID_GET_ORDER_INFO)))
        .build();
  }

  private static abstract class DeliveryServiceBaseDescriptorSupplier
      implements io.grpc.protobuf.ProtoFileDescriptorSupplier, io.grpc.protobuf.ProtoServiceDescriptorSupplier {
    DeliveryServiceBaseDescriptorSupplier() {}

    @java.lang.Override
    public com.google.protobuf.Descriptors.FileDescriptor getFileDescriptor() {
      return com.xyun.platform.grpc.Delivery.getDescriptor();
    }

    @java.lang.Override
    public com.google.protobuf.Descriptors.ServiceDescriptor getServiceDescriptor() {
      return getFileDescriptor().findServiceByName("DeliveryService");
    }
  }

  private static final class DeliveryServiceFileDescriptorSupplier
      extends DeliveryServiceBaseDescriptorSupplier {
    DeliveryServiceFileDescriptorSupplier() {}
  }

  private static final class DeliveryServiceMethodDescriptorSupplier
      extends DeliveryServiceBaseDescriptorSupplier
      implements io.grpc.protobuf.ProtoMethodDescriptorSupplier {
    private final java.lang.String methodName;

    DeliveryServiceMethodDescriptorSupplier(java.lang.String methodName) {
      this.methodName = methodName;
    }

    @java.lang.Override
    public com.google.protobuf.Descriptors.MethodDescriptor getMethodDescriptor() {
      return getServiceDescriptor().findMethodByName(methodName);
    }
  }

  private static volatile io.grpc.ServiceDescriptor serviceDescriptor;

  public static io.grpc.ServiceDescriptor getServiceDescriptor() {
    io.grpc.ServiceDescriptor result = serviceDescriptor;
    if (result == null) {
      synchronized (DeliveryServiceGrpc.class) {
        result = serviceDescriptor;
        if (result == null) {
          serviceDescriptor = result = io.grpc.ServiceDescriptor.newBuilder(SERVICE_NAME)
              .setSchemaDescriptor(new DeliveryServiceFileDescriptorSupplier())
              .addMethod(getMatchCardMethod())
              .addMethod(getWriteDeliveryLogMethod())
              .addMethod(getGetOrderInfoMethod())
              .build();
        }
      }
    }
    return result;
  }
}
