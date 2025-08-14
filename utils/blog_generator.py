import os
import google.generativeai as genai
from typing import List, Dict, Any, Optional
import json
from datetime import datetime

class BlogGenerator:
    """Blog generator using Google Gemini 2.5"""
    
    def __init__(self, model_name: str = "gemini-1.5-flash"):
        """
        Initialize the blog generator
        
        Args:
            model_name (str): Gemini model to use
        """
        self.model_name = model_name
        self.api_key = os.getenv('GOOGLE_API_KEY')
        
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY environment variable is required")
        
        # Configure Gemini
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)
        
        # Blog generation templates
        self.templates = {
            'default': self._get_default_template(),
            'technical': self._get_technical_template(),
            'casual': self._get_casual_template(),
            'academic': self._get_academic_template()
        }
    
    def generate_blog(self, prompt: str, context: List[Dict[str, Any]], 
                     style: str = 'default', max_tokens: int = 2000) -> str:
        """
        Generate a blog post using the provided context
        
        Args:
            prompt (str): User prompt for blog generation
            context (list): List of relevant documents from vector store
            style (str): Blog writing style
            max_tokens (int): Maximum tokens for generation
            
        Returns:
            str: Generated blog content
        """
        if not context:
            return self._generate_without_context(prompt, style, max_tokens)
        
        # Prepare context
        context_text = self._prepare_context(context)
        
        # Get appropriate template
        template = self.templates.get(style, self.templates['default'])
        
        # Create the full prompt
        full_prompt = template.format(
            user_prompt=prompt,
            context=context_text,
            max_length=max_tokens
        )
        
        try:
            # Generate content
            response = self.model.generate_content(full_prompt)
            
            if response.text:
                return self._format_blog_output(response.text)
            else:
                return "Sorry, I couldn't generate a blog post at this time. Please try again."
                
        except Exception as e:
            return f"Error generating blog: {str(e)}"
    
    def generate_blog_with_outline(self, prompt: str, context: List[Dict[str, Any]], 
                                  style: str = 'default') -> Dict[str, Any]:
        """
        Generate a blog post with outline first
        
        Args:
            prompt (str): User prompt
            context (list): Relevant documents
            style (str): Writing style
            
        Returns:
            dict: Blog with outline and content
        """
        # First generate outline
        outline_prompt = f"""
        Create a detailed outline for a blog post about: {prompt}
        
        Based on this context:
        {self._prepare_context(context)}
        
        Provide a structured outline with:
        1. Introduction
        2. Main sections (3-5 sections)
        3. Conclusion
        
        Each section should have 2-3 subsections.
        """
        
        try:
            outline_response = self.model.generate_content(outline_prompt)
            outline = outline_response.text if outline_response.text else "No outline generated"
            
            # Generate full blog using outline
            blog_prompt = f"""
            Write a comprehensive blog post based on this outline:
            
            {outline}
            
            Original prompt: {prompt}
            
            Context: {self._prepare_context(context)}
            
            Make sure the blog follows the outline structure and is engaging and informative.
            """
            
            blog_response = self.model.generate_content(blog_prompt)
            blog_content = blog_response.text if blog_response.text else "No content generated"
            
            return {
                'outline': outline,
                'content': self._format_blog_output(blog_content),
                'generated_at': datetime.now().isoformat(),
                'style': style,
                'context_sources': [doc['metadata'].get('source', 'Unknown') for doc in context]
            }
            
        except Exception as e:
            return {
                'error': f"Error generating blog with outline: {str(e)}",
                'outline': '',
                'content': '',
                'generated_at': datetime.now().isoformat()
            }
    
    def _generate_without_context(self, prompt: str, style: str, max_tokens: int) -> str:
        """Generate blog without context"""
        template = self.templates.get(style, self.templates['default'])
        
        full_prompt = template.format(
            user_prompt=prompt,
            context="No specific context provided. Generate based on general knowledge.",
            max_length=max_tokens
        )
        
        try:
            response = self.model.generate_content(full_prompt)
            return self._format_blog_output(response.text) if response.text else "No content generated"
        except Exception as e:
            return f"Error generating blog: {str(e)}"
    
    def _prepare_context(self, context: List[Dict[str, Any]]) -> str:
        """Prepare context for the prompt"""
        if not context:
            return "No context available."
        
        context_parts = []
        for i, doc in enumerate(context, 1):
            source = doc['metadata'].get('source', 'Unknown source')
            content = doc['content'][:500] + "..." if len(doc['content']) > 500 else doc['content']
            context_parts.append(f"Source {i} ({source}): {content}")
        
        return "\n\n".join(context_parts)
    
    def _format_blog_output(self, text: str) -> str:
        """Format the generated blog output"""
        # Clean up the text
        text = text.strip()
        
        # Ensure proper formatting
        if not text.startswith('#') and not text.startswith('##'):
            # Add a title if none exists
            lines = text.split('\n')
            if lines and not lines[0].strip().startswith('#'):
                text = f"# {lines[0].strip()}\n\n" + '\n'.join(lines[1:])
        
        return text
    
    def _get_default_template(self) -> str:
        """Default blog generation template"""
        return """
        You are an expert blog writer. Write a comprehensive and engaging blog post based on the following:

        User Request: {user_prompt}

        Context Information:
        {context}

        Instructions:
        1. Write a well-structured blog post with clear headings
        2. Use the provided context as your primary source of information
        3. Make the content engaging and informative
        4. Include relevant examples and explanations
        5. Write in a professional yet accessible tone
        6. Aim for approximately {max_length} words
        7. Use markdown formatting for structure

        Please generate a complete blog post that addresses the user's request while incorporating the context information.
        """
    
    def _get_technical_template(self) -> str:
        """Technical blog template"""
        return """
        You are a technical writer specializing in detailed, technical blog posts. Write a comprehensive technical blog post based on:

        User Request: {user_prompt}

        Technical Context:
        {context}

        Instructions:
        1. Write a detailed technical blog post with clear sections
        2. Include technical details, code examples if relevant, and explanations
        3. Use the provided context as your primary technical source
        4. Structure the content with clear headings and subheadings
        5. Include practical examples and use cases
        6. Write in a technical but accessible tone
        7. Aim for approximately {max_length} words
        8. Use markdown formatting with code blocks where appropriate

        Generate a technical blog post that thoroughly addresses the user's request.
        """
    
    def _get_casual_template(self) -> str:
        """Casual blog template"""
        return """
        You are a friendly and engaging blog writer. Write a casual, conversational blog post based on:

        User Request: {user_prompt}

        Context Information:
        {context}

        Instructions:
        1. Write a casual, conversational blog post
        2. Use a friendly and approachable tone
        3. Include personal anecdotes or relatable examples
        4. Make the content engaging and easy to read
        5. Use the provided context as your information source
        6. Write as if talking to a friend
        7. Aim for approximately {max_length} words
        8. Use markdown formatting for structure

        Generate a casual, engaging blog post that feels personal and relatable.
        """
    
    def _get_academic_template(self) -> str:
        """Academic blog template"""
        return """
        You are an academic writer. Write a scholarly blog post based on:

        User Request: {user_prompt}

        Academic Context:
        {context}

        Instructions:
        1. Write an academic-style blog post with proper citations and references
        2. Use formal, scholarly language
        3. Include analysis and critical thinking
        4. Reference the provided context as your primary source
        5. Structure with clear academic sections
        6. Include relevant theories or frameworks if applicable
        7. Aim for approximately {max_length} words
        8. Use markdown formatting with proper academic structure

        Generate an academic blog post that demonstrates scholarly analysis and critical thinking.
        """
    
    def get_available_styles(self) -> List[str]:
        """Get available blog writing styles"""
        return list(self.templates.keys())
    
    def customize_template(self, style: str, template: str):
        """Customize a template for a specific style"""
        self.templates[style] = template
    
    def generate_blog_series(self, topics: List[str], context: List[Dict[str, Any]], 
                           style: str = 'default') -> List[Dict[str, Any]]:
        """
        Generate a series of related blog posts
        
        Args:
            topics (list): List of related topics
            context (list): Shared context for all posts
            style (str): Writing style
            
        Returns:
            list: List of generated blog posts
        """
        series = []
        
        for i, topic in enumerate(topics, 1):
            try:
                blog = self.generate_blog(
                    prompt=f"Part {i} of series: {topic}",
                    context=context,
                    style=style
                )
                
                series.append({
                    'part': i,
                    'topic': topic,
                    'content': blog,
                    'generated_at': datetime.now().isoformat()
                })
                
            except Exception as e:
                series.append({
                    'part': i,
                    'topic': topic,
                    'error': str(e),
                    'content': '',
                    'generated_at': datetime.now().isoformat()
                })
        
        return series
