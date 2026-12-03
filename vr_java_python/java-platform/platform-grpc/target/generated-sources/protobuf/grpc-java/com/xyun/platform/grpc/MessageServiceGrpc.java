package com.xyun.platform.grpc;

import static io.grpc.MethodDescriptor.generateFullMethodName;

/**
 * <pre>
 * 消息服务
 * </pre>
 */
@javax.annotation.Generated(
    value = "by gRPC proto compiler (version 1.68.2)",
    comments = "Source: message.proto")
@io.grpc.stub.annotations.GrpcGenerated
public final class MessageServiceGrpc {

  private MessageServiceGrpc() {}

  public static final java.lang.String SERVICE_NAME = "xyun.platform.MessageService";

  // Static method descriptors that strictly reflect the proto.
  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.ReplyLogRequest,
      com.xyun.platform.grpc.Empty> getWriteReplyLogMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "WriteReplyLog",
      requestType = com.xyun.platform.grpc.ReplyLogRequest.class,
      responseType = com.xyun.platform.grpc.Empty.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.ReplyLogRequest,
      com.xyun.platform.grpc.Empty> getWriteReplyLogMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.ReplyLogRequest, com.xyun.platform.grpc.Empty> getWriteReplyLogMethod;
    if ((getWriteReplyLogMethod = MessageServiceGrpc.getWriteReplyLogMethod) == null) {
      synchronized (MessageServiceGrpc.class) {
        if ((getWriteReplyLogMethod = MessageServiceGrpc.getWriteReplyLogMethod) == null) {
          MessageServiceGrpc.getWriteReplyLogMethod = getWriteReplyLogMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.ReplyLogRequest, com.xyun.platform.grpc.Empty>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "WriteReplyLog"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.ReplyLogRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.Empty.getDefaultInstance()))
              .setSchemaDescriptor(new MessageServiceMethodDescriptorSupplier("WriteReplyLog"))
              .build();
        }
      }
    }
    return getWriteReplyLogMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.AIChatRequest,
      com.xyun.platform.grpc.Empty> getWriteAIChatMessageMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "WriteAIChatMessage",
      requestType = com.xyun.platform.grpc.AIChatRequest.class,
      responseType = com.xyun.platform.grpc.Empty.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.AIChatRequest,
      com.xyun.platform.grpc.Empty> getWriteAIChatMessageMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.AIChatRequest, com.xyun.platform.grpc.Empty> getWriteAIChatMessageMethod;
    if ((getWriteAIChatMessageMethod = MessageServiceGrpc.getWriteAIChatMessageMethod) == null) {
      synchronized (MessageServiceGrpc.class) {
        if ((getWriteAIChatMessageMethod = MessageServiceGrpc.getWriteAIChatMessageMethod) == null) {
          MessageServiceGrpc.getWriteAIChatMessageMethod = getWriteAIChatMessageMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.AIChatRequest, com.xyun.platform.grpc.Empty>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "WriteAIChatMessage"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.AIChatRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.Empty.getDefaultInstance()))
              .setSchemaDescriptor(new MessageServiceMethodDescriptorSupplier("WriteAIChatMessage"))
              .build();
        }
      }
    }
    return getWriteAIChatMessageMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.BlacklistRequest,
      com.xyun.platform.grpc.BlacklistResponse> getCheckBlacklistMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "CheckBlacklist",
      requestType = com.xyun.platform.grpc.BlacklistRequest.class,
      responseType = com.xyun.platform.grpc.BlacklistResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.BlacklistRequest,
      com.xyun.platform.grpc.BlacklistResponse> getCheckBlacklistMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.BlacklistRequest, com.xyun.platform.grpc.BlacklistResponse> getCheckBlacklistMethod;
    if ((getCheckBlacklistMethod = MessageServiceGrpc.getCheckBlacklistMethod) == null) {
      synchronized (MessageServiceGrpc.class) {
        if ((getCheckBlacklistMethod = MessageServiceGrpc.getCheckBlacklistMethod) == null) {
          MessageServiceGrpc.getCheckBlacklistMethod = getCheckBlacklistMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.BlacklistRequest, com.xyun.platform.grpc.BlacklistResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "CheckBlacklist"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.BlacklistRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.BlacklistResponse.getDefaultInstance()))
              .setSchemaDescriptor(new MessageServiceMethodDescriptorSupplier("CheckBlacklist"))
              .build();
        }
      }
    }
    return getCheckBlacklistMethod;
  }

  /**
   * Creates a new async stub that supports all call types for the service
   */
  public static MessageServiceStub newStub(io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<MessageServiceStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<MessageServiceStub>() {
        @java.lang.Override
        public MessageServiceStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new MessageServiceStub(channel, callOptions);
        }
      };
    return MessageServiceStub.newStub(factory, channel);
  }

  /**
   * Creates a new blocking-style stub that supports unary and streaming output calls on the service
   */
  public static MessageServiceBlockingStub newBlockingStub(
      io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<MessageServiceBlockingStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<MessageServiceBlockingStub>() {
        @java.lang.Override
        public MessageServiceBlockingStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new MessageServiceBlockingStub(channel, callOptions);
        }
      };
    return MessageServiceBlockingStub.newStub(factory, channel);
  }

  /**
   * Creates a new ListenableFuture-style stub that supports unary calls on the service
   */
  public static MessageServiceFutureStub newFutureStub(
      io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<MessageServiceFutureStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<MessageServiceFutureStub>() {
        @java.lang.Override
        public MessageServiceFutureStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new MessageServiceFutureStub(channel, callOptions);
        }
      };
    return MessageServiceFutureStub.newStub(factory, channel);
  }

  /**
   * <pre>
   * 消息服务
   * </pre>
   */
  public interface AsyncService {

    /**
     */
    default void writeReplyLog(com.xyun.platform.grpc.ReplyLogRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getWriteReplyLogMethod(), responseObserver);
    }

    /**
     */
    default void writeAIChatMessage(com.xyun.platform.grpc.AIChatRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getWriteAIChatMessageMethod(), responseObserver);
    }

    /**
     */
    default void checkBlacklist(com.xyun.platform.grpc.BlacklistRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.BlacklistResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getCheckBlacklistMethod(), responseObserver);
    }
  }

  /**
   * Base class for the server implementation of the service MessageService.
   * <pre>
   * 消息服务
   * </pre>
   */
  public static abstract class MessageServiceImplBase
      implements io.grpc.BindableService, AsyncService {

    @java.lang.Override public final io.grpc.ServerServiceDefinition bindService() {
      return MessageServiceGrpc.bindService(this);
    }
  }

  /**
   * A stub to allow clients to do asynchronous rpc calls to service MessageService.
   * <pre>
   * 消息服务
   * </pre>
   */
  public static final class MessageServiceStub
      extends io.grpc.stub.AbstractAsyncStub<MessageServiceStub> {
    private MessageServiceStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected MessageServiceStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new MessageServiceStub(channel, callOptions);
    }

    /**
     */
    public void writeReplyLog(com.xyun.platform.grpc.ReplyLogRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getWriteReplyLogMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void writeAIChatMessage(com.xyun.platform.grpc.AIChatRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getWriteAIChatMessageMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void checkBlacklist(com.xyun.platform.grpc.BlacklistRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.BlacklistResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getCheckBlacklistMethod(), getCallOptions()), request, responseObserver);
    }
  }

  /**
   * A stub to allow clients to do synchronous rpc calls to service MessageService.
   * <pre>
   * 消息服务
   * </pre>
   */
  public static final class MessageServiceBlockingStub
      extends io.grpc.stub.AbstractBlockingStub<MessageServiceBlockingStub> {
    private MessageServiceBlockingStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected MessageServiceBlockingStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new MessageServiceBlockingStub(channel, callOptions);
    }

    /**
     */
    public com.xyun.platform.grpc.Empty writeReplyLog(com.xyun.platform.grpc.ReplyLogRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getWriteReplyLogMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.Empty writeAIChatMessage(com.xyun.platform.grpc.AIChatRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getWriteAIChatMessageMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.BlacklistResponse checkBlacklist(com.xyun.platform.grpc.BlacklistRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getCheckBlacklistMethod(), getCallOptions(), request);
    }
  }

  /**
   * A stub to allow clients to do ListenableFuture-style rpc calls to service MessageService.
   * <pre>
   * 消息服务
   * </pre>
   */
  public static final class MessageServiceFutureStub
      extends io.grpc.stub.AbstractFutureStub<MessageServiceFutureStub> {
    private MessageServiceFutureStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected MessageServiceFutureStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new MessageServiceFutureStub(channel, callOptions);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.Empty> writeReplyLog(
        com.xyun.platform.grpc.ReplyLogRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getWriteReplyLogMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.Empty> writeAIChatMessage(
        com.xyun.platform.grpc.AIChatRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getWriteAIChatMessageMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.BlacklistResponse> checkBlacklist(
        com.xyun.platform.grpc.BlacklistRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getCheckBlacklistMethod(), getCallOptions()), request);
    }
  }

  private static final int METHODID_WRITE_REPLY_LOG = 0;
  private static final int METHODID_WRITE_AICHAT_MESSAGE = 1;
  private static final int METHODID_CHECK_BLACKLIST = 2;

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
        case METHODID_WRITE_REPLY_LOG:
          serviceImpl.writeReplyLog((com.xyun.platform.grpc.ReplyLogRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty>) responseObserver);
          break;
        case METHODID_WRITE_AICHAT_MESSAGE:
          serviceImpl.writeAIChatMessage((com.xyun.platform.grpc.AIChatRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.Empty>) responseObserver);
          break;
        case METHODID_CHECK_BLACKLIST:
          serviceImpl.checkBlacklist((com.xyun.platform.grpc.BlacklistRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.BlacklistResponse>) responseObserver);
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
          getWriteReplyLogMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.ReplyLogRequest,
              com.xyun.platform.grpc.Empty>(
                service, METHODID_WRITE_REPLY_LOG)))
        .addMethod(
          getWriteAIChatMessageMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.AIChatRequest,
              com.xyun.platform.grpc.Empty>(
                service, METHODID_WRITE_AICHAT_MESSAGE)))
        .addMethod(
          getCheckBlacklistMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.BlacklistRequest,
              com.xyun.platform.grpc.BlacklistResponse>(
                service, METHODID_CHECK_BLACKLIST)))
        .build();
  }

  private static abstract class MessageServiceBaseDescriptorSupplier
      implements io.grpc.protobuf.ProtoFileDescriptorSupplier, io.grpc.protobuf.ProtoServiceDescriptorSupplier {
    MessageServiceBaseDescriptorSupplier() {}

    @java.lang.Override
    public com.google.protobuf.Descriptors.FileDescriptor getFileDescriptor() {
      return com.xyun.platform.grpc.Message.getDescriptor();
    }

    @java.lang.Override
    public com.google.protobuf.Descriptors.ServiceDescriptor getServiceDescriptor() {
      return getFileDescriptor().findServiceByName("MessageService");
    }
  }

  private static final class MessageServiceFileDescriptorSupplier
      extends MessageServiceBaseDescriptorSupplier {
    MessageServiceFileDescriptorSupplier() {}
  }

  private static final class MessageServiceMethodDescriptorSupplier
      extends MessageServiceBaseDescriptorSupplier
      implements io.grpc.protobuf.ProtoMethodDescriptorSupplier {
    private final java.lang.String methodName;

    MessageServiceMethodDescriptorSupplier(java.lang.String methodName) {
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
      synchronized (MessageServiceGrpc.class) {
        result = serviceDescriptor;
        if (result == null) {
          serviceDescriptor = result = io.grpc.ServiceDescriptor.newBuilder(SERVICE_NAME)
              .setSchemaDescriptor(new MessageServiceFileDescriptorSupplier())
              .addMethod(getWriteReplyLogMethod())
              .addMethod(getWriteAIChatMessageMethod())
              .addMethod(getCheckBlacklistMethod())
              .build();
        }
      }
    }
    return result;
  }
}
