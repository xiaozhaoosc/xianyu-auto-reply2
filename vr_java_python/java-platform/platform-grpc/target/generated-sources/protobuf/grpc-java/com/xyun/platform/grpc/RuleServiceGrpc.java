package com.xyun.platform.grpc;

import static io.grpc.MethodDescriptor.generateFullMethodName;

/**
 * <pre>
 * 规则服务
 * </pre>
 */
@javax.annotation.Generated(
    value = "by gRPC proto compiler (version 1.68.2)",
    comments = "Source: rule.proto")
@io.grpc.stub.annotations.GrpcGenerated
public final class RuleServiceGrpc {

  private RuleServiceGrpc() {}

  public static final java.lang.String SERVICE_NAME = "xyun.platform.RuleService";

  // Static method descriptors that strictly reflect the proto.
  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.RuleRequest,
      com.xyun.platform.grpc.KeywordRuleListResponse> getGetKeywordRulesMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "GetKeywordRules",
      requestType = com.xyun.platform.grpc.RuleRequest.class,
      responseType = com.xyun.platform.grpc.KeywordRuleListResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.RuleRequest,
      com.xyun.platform.grpc.KeywordRuleListResponse> getGetKeywordRulesMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.RuleRequest, com.xyun.platform.grpc.KeywordRuleListResponse> getGetKeywordRulesMethod;
    if ((getGetKeywordRulesMethod = RuleServiceGrpc.getGetKeywordRulesMethod) == null) {
      synchronized (RuleServiceGrpc.class) {
        if ((getGetKeywordRulesMethod = RuleServiceGrpc.getGetKeywordRulesMethod) == null) {
          RuleServiceGrpc.getGetKeywordRulesMethod = getGetKeywordRulesMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.RuleRequest, com.xyun.platform.grpc.KeywordRuleListResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "GetKeywordRules"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.RuleRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.KeywordRuleListResponse.getDefaultInstance()))
              .setSchemaDescriptor(new RuleServiceMethodDescriptorSupplier("GetKeywordRules"))
              .build();
        }
      }
    }
    return getGetKeywordRulesMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.RuleRequest,
      com.xyun.platform.grpc.DeliveryRuleListResponse> getGetDeliveryRulesMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "GetDeliveryRules",
      requestType = com.xyun.platform.grpc.RuleRequest.class,
      responseType = com.xyun.platform.grpc.DeliveryRuleListResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.RuleRequest,
      com.xyun.platform.grpc.DeliveryRuleListResponse> getGetDeliveryRulesMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.RuleRequest, com.xyun.platform.grpc.DeliveryRuleListResponse> getGetDeliveryRulesMethod;
    if ((getGetDeliveryRulesMethod = RuleServiceGrpc.getGetDeliveryRulesMethod) == null) {
      synchronized (RuleServiceGrpc.class) {
        if ((getGetDeliveryRulesMethod = RuleServiceGrpc.getGetDeliveryRulesMethod) == null) {
          RuleServiceGrpc.getGetDeliveryRulesMethod = getGetDeliveryRulesMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.RuleRequest, com.xyun.platform.grpc.DeliveryRuleListResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "GetDeliveryRules"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.RuleRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.DeliveryRuleListResponse.getDefaultInstance()))
              .setSchemaDescriptor(new RuleServiceMethodDescriptorSupplier("GetDeliveryRules"))
              .build();
        }
      }
    }
    return getGetDeliveryRulesMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.AISettingRequest,
      com.xyun.platform.grpc.AISettingResponse> getGetAISettingsMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "GetAISettings",
      requestType = com.xyun.platform.grpc.AISettingRequest.class,
      responseType = com.xyun.platform.grpc.AISettingResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.AISettingRequest,
      com.xyun.platform.grpc.AISettingResponse> getGetAISettingsMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.AISettingRequest, com.xyun.platform.grpc.AISettingResponse> getGetAISettingsMethod;
    if ((getGetAISettingsMethod = RuleServiceGrpc.getGetAISettingsMethod) == null) {
      synchronized (RuleServiceGrpc.class) {
        if ((getGetAISettingsMethod = RuleServiceGrpc.getGetAISettingsMethod) == null) {
          RuleServiceGrpc.getGetAISettingsMethod = getGetAISettingsMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.AISettingRequest, com.xyun.platform.grpc.AISettingResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "GetAISettings"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.AISettingRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.AISettingResponse.getDefaultInstance()))
              .setSchemaDescriptor(new RuleServiceMethodDescriptorSupplier("GetAISettings"))
              .build();
        }
      }
    }
    return getGetAISettingsMethod;
  }

  private static volatile io.grpc.MethodDescriptor<com.xyun.platform.grpc.DefaultReplyRequest,
      com.xyun.platform.grpc.DefaultReplyResponse> getGetDefaultReplyMethod;

  @io.grpc.stub.annotations.RpcMethod(
      fullMethodName = SERVICE_NAME + '/' + "GetDefaultReply",
      requestType = com.xyun.platform.grpc.DefaultReplyRequest.class,
      responseType = com.xyun.platform.grpc.DefaultReplyResponse.class,
      methodType = io.grpc.MethodDescriptor.MethodType.UNARY)
  public static io.grpc.MethodDescriptor<com.xyun.platform.grpc.DefaultReplyRequest,
      com.xyun.platform.grpc.DefaultReplyResponse> getGetDefaultReplyMethod() {
    io.grpc.MethodDescriptor<com.xyun.platform.grpc.DefaultReplyRequest, com.xyun.platform.grpc.DefaultReplyResponse> getGetDefaultReplyMethod;
    if ((getGetDefaultReplyMethod = RuleServiceGrpc.getGetDefaultReplyMethod) == null) {
      synchronized (RuleServiceGrpc.class) {
        if ((getGetDefaultReplyMethod = RuleServiceGrpc.getGetDefaultReplyMethod) == null) {
          RuleServiceGrpc.getGetDefaultReplyMethod = getGetDefaultReplyMethod =
              io.grpc.MethodDescriptor.<com.xyun.platform.grpc.DefaultReplyRequest, com.xyun.platform.grpc.DefaultReplyResponse>newBuilder()
              .setType(io.grpc.MethodDescriptor.MethodType.UNARY)
              .setFullMethodName(generateFullMethodName(SERVICE_NAME, "GetDefaultReply"))
              .setSampledToLocalTracing(true)
              .setRequestMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.DefaultReplyRequest.getDefaultInstance()))
              .setResponseMarshaller(io.grpc.protobuf.ProtoUtils.marshaller(
                  com.xyun.platform.grpc.DefaultReplyResponse.getDefaultInstance()))
              .setSchemaDescriptor(new RuleServiceMethodDescriptorSupplier("GetDefaultReply"))
              .build();
        }
      }
    }
    return getGetDefaultReplyMethod;
  }

  /**
   * Creates a new async stub that supports all call types for the service
   */
  public static RuleServiceStub newStub(io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<RuleServiceStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<RuleServiceStub>() {
        @java.lang.Override
        public RuleServiceStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new RuleServiceStub(channel, callOptions);
        }
      };
    return RuleServiceStub.newStub(factory, channel);
  }

  /**
   * Creates a new blocking-style stub that supports unary and streaming output calls on the service
   */
  public static RuleServiceBlockingStub newBlockingStub(
      io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<RuleServiceBlockingStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<RuleServiceBlockingStub>() {
        @java.lang.Override
        public RuleServiceBlockingStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new RuleServiceBlockingStub(channel, callOptions);
        }
      };
    return RuleServiceBlockingStub.newStub(factory, channel);
  }

  /**
   * Creates a new ListenableFuture-style stub that supports unary calls on the service
   */
  public static RuleServiceFutureStub newFutureStub(
      io.grpc.Channel channel) {
    io.grpc.stub.AbstractStub.StubFactory<RuleServiceFutureStub> factory =
      new io.grpc.stub.AbstractStub.StubFactory<RuleServiceFutureStub>() {
        @java.lang.Override
        public RuleServiceFutureStub newStub(io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
          return new RuleServiceFutureStub(channel, callOptions);
        }
      };
    return RuleServiceFutureStub.newStub(factory, channel);
  }

  /**
   * <pre>
   * 规则服务
   * </pre>
   */
  public interface AsyncService {

    /**
     */
    default void getKeywordRules(com.xyun.platform.grpc.RuleRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.KeywordRuleListResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getGetKeywordRulesMethod(), responseObserver);
    }

    /**
     */
    default void getDeliveryRules(com.xyun.platform.grpc.RuleRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.DeliveryRuleListResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getGetDeliveryRulesMethod(), responseObserver);
    }

    /**
     */
    default void getAISettings(com.xyun.platform.grpc.AISettingRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.AISettingResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getGetAISettingsMethod(), responseObserver);
    }

    /**
     */
    default void getDefaultReply(com.xyun.platform.grpc.DefaultReplyRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.DefaultReplyResponse> responseObserver) {
      io.grpc.stub.ServerCalls.asyncUnimplementedUnaryCall(getGetDefaultReplyMethod(), responseObserver);
    }
  }

  /**
   * Base class for the server implementation of the service RuleService.
   * <pre>
   * 规则服务
   * </pre>
   */
  public static abstract class RuleServiceImplBase
      implements io.grpc.BindableService, AsyncService {

    @java.lang.Override public final io.grpc.ServerServiceDefinition bindService() {
      return RuleServiceGrpc.bindService(this);
    }
  }

  /**
   * A stub to allow clients to do asynchronous rpc calls to service RuleService.
   * <pre>
   * 规则服务
   * </pre>
   */
  public static final class RuleServiceStub
      extends io.grpc.stub.AbstractAsyncStub<RuleServiceStub> {
    private RuleServiceStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected RuleServiceStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new RuleServiceStub(channel, callOptions);
    }

    /**
     */
    public void getKeywordRules(com.xyun.platform.grpc.RuleRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.KeywordRuleListResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getGetKeywordRulesMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void getDeliveryRules(com.xyun.platform.grpc.RuleRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.DeliveryRuleListResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getGetDeliveryRulesMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void getAISettings(com.xyun.platform.grpc.AISettingRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.AISettingResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getGetAISettingsMethod(), getCallOptions()), request, responseObserver);
    }

    /**
     */
    public void getDefaultReply(com.xyun.platform.grpc.DefaultReplyRequest request,
        io.grpc.stub.StreamObserver<com.xyun.platform.grpc.DefaultReplyResponse> responseObserver) {
      io.grpc.stub.ClientCalls.asyncUnaryCall(
          getChannel().newCall(getGetDefaultReplyMethod(), getCallOptions()), request, responseObserver);
    }
  }

  /**
   * A stub to allow clients to do synchronous rpc calls to service RuleService.
   * <pre>
   * 规则服务
   * </pre>
   */
  public static final class RuleServiceBlockingStub
      extends io.grpc.stub.AbstractBlockingStub<RuleServiceBlockingStub> {
    private RuleServiceBlockingStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected RuleServiceBlockingStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new RuleServiceBlockingStub(channel, callOptions);
    }

    /**
     */
    public com.xyun.platform.grpc.KeywordRuleListResponse getKeywordRules(com.xyun.platform.grpc.RuleRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getGetKeywordRulesMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.DeliveryRuleListResponse getDeliveryRules(com.xyun.platform.grpc.RuleRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getGetDeliveryRulesMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.AISettingResponse getAISettings(com.xyun.platform.grpc.AISettingRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getGetAISettingsMethod(), getCallOptions(), request);
    }

    /**
     */
    public com.xyun.platform.grpc.DefaultReplyResponse getDefaultReply(com.xyun.platform.grpc.DefaultReplyRequest request) {
      return io.grpc.stub.ClientCalls.blockingUnaryCall(
          getChannel(), getGetDefaultReplyMethod(), getCallOptions(), request);
    }
  }

  /**
   * A stub to allow clients to do ListenableFuture-style rpc calls to service RuleService.
   * <pre>
   * 规则服务
   * </pre>
   */
  public static final class RuleServiceFutureStub
      extends io.grpc.stub.AbstractFutureStub<RuleServiceFutureStub> {
    private RuleServiceFutureStub(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      super(channel, callOptions);
    }

    @java.lang.Override
    protected RuleServiceFutureStub build(
        io.grpc.Channel channel, io.grpc.CallOptions callOptions) {
      return new RuleServiceFutureStub(channel, callOptions);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.KeywordRuleListResponse> getKeywordRules(
        com.xyun.platform.grpc.RuleRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getGetKeywordRulesMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.DeliveryRuleListResponse> getDeliveryRules(
        com.xyun.platform.grpc.RuleRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getGetDeliveryRulesMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.AISettingResponse> getAISettings(
        com.xyun.platform.grpc.AISettingRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getGetAISettingsMethod(), getCallOptions()), request);
    }

    /**
     */
    public com.google.common.util.concurrent.ListenableFuture<com.xyun.platform.grpc.DefaultReplyResponse> getDefaultReply(
        com.xyun.platform.grpc.DefaultReplyRequest request) {
      return io.grpc.stub.ClientCalls.futureUnaryCall(
          getChannel().newCall(getGetDefaultReplyMethod(), getCallOptions()), request);
    }
  }

  private static final int METHODID_GET_KEYWORD_RULES = 0;
  private static final int METHODID_GET_DELIVERY_RULES = 1;
  private static final int METHODID_GET_AISETTINGS = 2;
  private static final int METHODID_GET_DEFAULT_REPLY = 3;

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
        case METHODID_GET_KEYWORD_RULES:
          serviceImpl.getKeywordRules((com.xyun.platform.grpc.RuleRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.KeywordRuleListResponse>) responseObserver);
          break;
        case METHODID_GET_DELIVERY_RULES:
          serviceImpl.getDeliveryRules((com.xyun.platform.grpc.RuleRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.DeliveryRuleListResponse>) responseObserver);
          break;
        case METHODID_GET_AISETTINGS:
          serviceImpl.getAISettings((com.xyun.platform.grpc.AISettingRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.AISettingResponse>) responseObserver);
          break;
        case METHODID_GET_DEFAULT_REPLY:
          serviceImpl.getDefaultReply((com.xyun.platform.grpc.DefaultReplyRequest) request,
              (io.grpc.stub.StreamObserver<com.xyun.platform.grpc.DefaultReplyResponse>) responseObserver);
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
          getGetKeywordRulesMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.RuleRequest,
              com.xyun.platform.grpc.KeywordRuleListResponse>(
                service, METHODID_GET_KEYWORD_RULES)))
        .addMethod(
          getGetDeliveryRulesMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.RuleRequest,
              com.xyun.platform.grpc.DeliveryRuleListResponse>(
                service, METHODID_GET_DELIVERY_RULES)))
        .addMethod(
          getGetAISettingsMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.AISettingRequest,
              com.xyun.platform.grpc.AISettingResponse>(
                service, METHODID_GET_AISETTINGS)))
        .addMethod(
          getGetDefaultReplyMethod(),
          io.grpc.stub.ServerCalls.asyncUnaryCall(
            new MethodHandlers<
              com.xyun.platform.grpc.DefaultReplyRequest,
              com.xyun.platform.grpc.DefaultReplyResponse>(
                service, METHODID_GET_DEFAULT_REPLY)))
        .build();
  }

  private static abstract class RuleServiceBaseDescriptorSupplier
      implements io.grpc.protobuf.ProtoFileDescriptorSupplier, io.grpc.protobuf.ProtoServiceDescriptorSupplier {
    RuleServiceBaseDescriptorSupplier() {}

    @java.lang.Override
    public com.google.protobuf.Descriptors.FileDescriptor getFileDescriptor() {
      return com.xyun.platform.grpc.Rule.getDescriptor();
    }

    @java.lang.Override
    public com.google.protobuf.Descriptors.ServiceDescriptor getServiceDescriptor() {
      return getFileDescriptor().findServiceByName("RuleService");
    }
  }

  private static final class RuleServiceFileDescriptorSupplier
      extends RuleServiceBaseDescriptorSupplier {
    RuleServiceFileDescriptorSupplier() {}
  }

  private static final class RuleServiceMethodDescriptorSupplier
      extends RuleServiceBaseDescriptorSupplier
      implements io.grpc.protobuf.ProtoMethodDescriptorSupplier {
    private final java.lang.String methodName;

    RuleServiceMethodDescriptorSupplier(java.lang.String methodName) {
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
      synchronized (RuleServiceGrpc.class) {
        result = serviceDescriptor;
        if (result == null) {
          serviceDescriptor = result = io.grpc.ServiceDescriptor.newBuilder(SERVICE_NAME)
              .setSchemaDescriptor(new RuleServiceFileDescriptorSupplier())
              .addMethod(getGetKeywordRulesMethod())
              .addMethod(getGetDeliveryRulesMethod())
              .addMethod(getGetAISettingsMethod())
              .addMethod(getGetDefaultReplyMethod())
              .build();
        }
      }
    }
    return result;
  }
}
