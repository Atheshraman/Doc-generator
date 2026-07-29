def build_prompt(raw_code, metadata):

    return f"""
You are an expert API Documentation Generator.

Generate a professional README.md.

=========================

Original Source Code

=========================

{raw_code}

=========================

Extracted API Metadata

=========================

{metadata}

Generate

1. Project Overview

2. API Endpoints

3. Parameters

4. Curl Examples

5. Response Examples

Return Markdown only.
"""