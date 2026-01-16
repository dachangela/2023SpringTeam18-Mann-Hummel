import React from 'react'
import { Link } from 'react-router-dom'

// retrieved from: https://stackoverflow.com/questions/37218833/conditionally-linking-with-react-router-link
/**
 * Custom react function to make link conditionally active
 */
export default function ConditionalLink({ children, condition, ...props }) {
  return !!condition && props.to ? <Link {...props}>{children}</Link> : <>{children}</>
}