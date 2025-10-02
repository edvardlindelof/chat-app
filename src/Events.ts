/* tslint:disable */
/* eslint-disable */
/**
/* This file was automatically generated from pydantic models by running pydantic2ts.
/* Do not modify it by hand - just update the pydantic models and then re-run the script
*/

export interface A {
  a_field: number;
}
export interface AISDKMessage {
  role: "user" | "assistant" | "system";
  parts: AISDKMessagePart[];
}
export interface AISDKMessagePart {
  type: "text";
  text: string;
}
export interface AISDKRequest {
  id: string;
  messages: AISDKMessage[];
  trigger: string;
  first?: boolean;
}
export interface B {
  a_field: number;
  type?: "b";
  b_field: string;
}
export interface C {
  a_field: number;
  c_field: string;
}
export interface ChatEvent {
  id?: string;
  event: Event | B;
}
export interface Event {
  type?: "event";
  number: number;
}
