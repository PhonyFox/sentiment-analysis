import React from 'react';
import spinnerImg from '../../assets/images/spinner.gif'

const SpinningComponent = () => {
    return (
        <div className='d-flex justify-content-center align-content-center'>
            <img src={spinnerImg} alt="spinner" />
        </div>
    )
}

export default SpinningComponent;